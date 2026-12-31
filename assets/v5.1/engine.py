# AI executor only. Call collect(api_key, year, name) with approved runtime input.
# Run once. No API key in source, CLI args, output files or logs.
import concurrent.futures as cf
import datetime as dt
import re, threading, time, unicodedata
from urllib.parse import urlsplit
import json
import ssl
import urllib.request as ur
import urllib.error as ue

class NoRedirect(ur.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs): return None
def _post(opener, api_key, payload, timeout):
    req=ur.Request(URL,data=json.dumps(payload).encode("utf-8"),
                   headers={"Authorization":"Bearer "+api_key,"Content-Type":"application/json"},method="POST")
    try:
        with opener.open(req,timeout=timeout) as r:
            raw=r.read(4_000_001)
            if len(raw)>4_000_000: return r.status,{}
            return r.status,json.loads(raw)
    except ue.HTTPError as err:
        status=err.code
        err.close()
        return status,{}

URL = "https://i.weread.qq.com/api/agent/gateway"
TZ = dt.timezone(dt.timedelta(hours=8))
def seq(v): return v if isinstance(v, list) else []
def obj(v): return v if isinstance(v, dict) else {}
def s(v, n=160): return v.strip()[:n] if isinstance(v,str) else ""
def author_key(v):
    t=unicodedata.normalize("NFKC",s(v)).casefold()
    # Only remove a leading, explicit nationality label. Leave personal names intact.
    t=re.sub(r"^\s*(?:\[|\(|【|〔)(?:法|法国|英|英国|美|美国|德|德国|俄|俄罗斯|日|日本|意|意大利|西|西班牙|波|波兰|加|加拿大|奥|奥地利|捷|捷克|中|中国|韩|韩国)(?:\]|\)|】|〕)\s*","",t)
    return re.sub(r"[\s·・‧•⋅.．]+","",t)
def ident(v): return str(v)[:150] if isinstance(v,(int,str)) and not isinstance(v,bool) else ""
def unique(v): return list(dict.fromkeys(x for x in map(ident,v) if x))
def number(v): return isinstance(v,(int,float)) and not isinstance(v,bool) and 0<=v<float("inf")
def cover(v):
    try:
        u=urlsplit(v)
        if u.scheme=="https" and not u.username and not u.password and u.port is None and re.fullmatch(r"(?:[a-z0-9-]+\.)*(?:qpic\.cn|gtimg\.com|weread\.qq\.com|myqcloud\.com)",u.hostname or "",re.I):
            return v
    except (TypeError,ValueError): pass
    return ""
def display_title(v):
    # Strip only explicit trailing promotional parentheticals; retain subtitles, volumes and editions.
    t=s(v)
    while True:
        m=re.search(r"[（(]([^（）()]+)[）)]\s*$",t)
        if not m: break
        suffix=m.group(1).strip()
        promotion=(re.search(r"(?:主演|领衔主演|热播|热映|影视化|影视剧|电视剧|电影|网剧|动画).{0,30}(?:原著|改编|同名|热播|热映)|(?:同名|热播|热映).{0,30}(?:电视剧|电影|网剧|影视剧|动画)|(?:推荐|畅销|限时|特价|重磅上市|全网热销|豆瓣高分)$",suffix)
                   or re.fullmatch(r"[^：:，,]{1,40}(?:作品系列|作品丛书|文集系列)",suffix))
        if not promotion or not t[:m.start()].strip(): break
        t=t[:m.start()].rstrip()
    return t
def book(v):
    v=obj(v)
    if not s(v.get("title")): return None
    return {"title":display_title(v.get("title")),"author":s(v.get("author")),"cover":cover(v.get("cover")),"category":s(v.get("category") or v.get("categoryTitle"),60)}
class Fault(Exception): pass

def collect(api_key, year, name):
    year=int(year); begin=dt.datetime(year,1,1,tzinfo=TZ).timestamp(); end=dt.datetime(year+1,1,1,tzinfo=TZ).timestamp()
    deadline=time.monotonic()+42; lock=threading.Lock(); tls=threading.local()
    count=0; stopped=False; gaps=set(); cache={}; notes=[]; progress={}
    def request(endpoint, **params):
        nonlocal count,stopped
        with lock:
            left=deadline-time.monotonic()
            if stopped or count>=46 or left<1:
                gaps.add("达到采集预算，未完成全部素材"); return None
            count+=1
        try:
            if not hasattr(tls,"opener"):
                tls.opener=ur.build_opener(NoRedirect(),ur.HTTPSHandler(context=ssl.create_default_context()))
            status,raw=_post(tls.opener,api_key,{**params,"api_name":endpoint,"skill_version":"1.0.7"},min(6,left))
            if status in (401,403,429):
                with lock: stopped=True; gaps.add("授权失败或限流，停止请求（HTTP "+str(status)+"）")
                return None
            if status!=200:
                with lock: gaps.add(endpoint+" 未完成")
                return None
            j=obj(raw)
            if not j or ("errcode" in j and str(j["errcode"]) not in ("0","None")):
                with lock: gaps.add(endpoint+" 业务错误")
                return None
            return obj(j.get("data")) or j
        except (ue.URLError,OSError,ValueError):
            with lock: gaps.add(endpoint+" 连接失败或超时")
            return None
    d=request("/readdata/detail",mode="annually",baseTime=0 if year==dt.datetime.now(TZ).year else int(begin+86400))
    if not d: raise Fault("年度接口未返回有效数据；请检查授权或网络，不生成书展。")
    share=obj(d.get("shareInfo"))
    if not (number(d.get("totalReadTime")) or number(d.get("readDays")) or isinstance(share.get("finishReadingBookIds"),list)):
        raise Fault("年度接口数据无有效统计字段。")
    if number(d.get("baseTime")) and d["baseTime"]>0 and not begin<=d["baseTime"]<end:
        raise Fault("年度口径不匹配。")
    finished=unique(seq(share.get("finishReadingBookIds"))) if isinstance(share.get("finishReadingBookIds"),list) else None
    read=unique((finished or [])+seq(share.get("hadReadingBookIds")))
    ranked=[x for x in seq(d.get("readLongest")) if isinstance(x,dict) and book(x.get("book")) and ident(obj(x.get("book")).get("bookId"))]
    for x in ranked: cache[ident(x["book"]["bookId"])]=book(x["book"])
    index=request("/user/notebooks",count=100) or {}
    notebook=[]
    for x in seq(index.get("books")):
        x=obj(x); b=obj(x.get("book") or x.get("bookInfo") or x)
        i=ident(x.get("bookId") or b.get("bookId"))
        if i not in read: continue
        if book(b) and i not in cache: cache[i]=book(b)
        score=sum(x[k] for k in ("noteCount","reviewCount","bookmarkCount") if number(x.get(k)))
        if score>0: notebook.append((score,i))
    if index.get("hasMore"): gaps.add("笔记索引仅采集首批")
    candidates=unique([i for _,i in sorted(notebook,reverse=True)]+[ident(x["book"]["bookId"]) for x in ranked]+(finished or []))
    selected=[i for i in candidates if i in read][:4]
    waiting=[i for i in unique([ident(x["book"]["bookId"]) for x in ranked]+read) if finished is not None and i not in finished][:4]
    def task(t):
        kind,i=t
        if kind=="info":
            r=request("/book/info",bookId=i) or {}; b=book(r.get("bookInfo") or r.get("book") or r)
            if b: 
                with lock: cache[i]=b
        elif kind=="progress":
            r=request("/book/getprogress",bookId=i) or {}; b=obj(r.get("book"))
            if number(b.get("progress")) and 0<b["progress"]<100 and not b.get("finishTime"):
                with lock: progress[i]=True
        else:
            r=(request("/book/bookmarklist",bookId=i) if kind=="highlight" else request("/review/list/mine",bookid=i,count=100,synckey=0)) or {}
            rows=seq(r.get("updated")) if kind=="highlight" else [obj(x).get("review") or obj(x) for x in seq(r.get("reviews"))]
            found=[]
            for x in rows:
                x=obj(x); ts=x.get("createTime")
                if not number(ts) or not begin<=ts<end: continue
                raw=x.get("markText") if kind=="highlight" else x.get("abstract")
                thought="" if kind=="highlight" else x.get("content")
                q=s(raw,120); n=s(thought,120)
                if not(q or n) or re.search(r"wrk-[A-Za-z0-9_-]{8,}",q+" "+n): continue
                found.append({"bookId":i,"kind":kind,"quote":q,"note":n,"quoteExcerpt":len(s(raw,10000))>120,"noteExcerpt":len(s(thought,10000))>120,
                              "date":dt.datetime.fromtimestamp(ts,TZ).date().isoformat()})
            # Keep a few usable, varied notes rather than exposing every item.
            found.sort(key=lambda e:(bool(e["quote"] and e["note"]),not e["quoteExcerpt"],not e["noteExcerpt"],15<=len(e["note"] or e["quote"])<=85),reverse=True)
            with lock: notes.extend(found[:(5 if kind=="thought" else 2)])
    # Prioritize notes and their metadata, then remaining covers and unfinished candidates.
    priority=list(dict.fromkeys([i for i in selected if i not in cache]))
    jobs=[("info",i) for i in priority]+[(k,i) for i in selected for k in ("thought","highlight")]
    jobs += [("progress",i) for i in waiting]+[("info",i) for i in waiting if i not in cache and i not in priority and i not in (finished or [])]
    jobs += [("info",i) for i in (finished or []) if i not in cache and i not in priority]
    with cf.ThreadPoolExecutor(max_workers=4) as pool:
        # Small batches avoid queued work after deadline or rate-limit.
        for pos in range(0,len(jobs),4):
            if stopped or time.monotonic()>=deadline-1 or count>=46: gaps.add("达到预算或接口限制，部分素材未获取"); break
            list(pool.map(task,jobs[pos:pos+4]))
    known=[i for i in read if i in cache]
    aliases={i:"B%03d"%(j+1) for j,i in enumerate(known)}
    books=[{"id":aliases[i],**cache[i],"finished":i in (finished or []),
            "unfinished":bool(progress.get(i)) and year==dt.datetime.now(TZ).year} for i in known]
    evidence=[]; seen=set()
    for x in sorted(notes,key=lambda e:(e["date"],e["bookId"],e["kind"])):
        i=x["bookId"]; k=(i,x["quote"],x["note"])
        if i not in aliases or k in seen: continue
        seen.add(k); evidence.append({**x,"bookId":aliases[i],"id":"E%03d"%(len(evidence)+1)})
    metrics=[]
    if number(d.get("totalReadTime")): metrics.append({"value":format(d["totalReadTime"]/3600,".1f"),"label":"小时 · 阅读/收听"})
    if number(d.get("readDays")): metrics.append({"value":str(d["readDays"]),"label":"阅读日"})
    for x in seq(d.get("readStat")):
        x=obj(x); c=s(x.get("counts"))
        if x.get("stat")=="笔记" and re.fullmatch(r"\d+\s*条",c):
            metrics.append({"value":re.match(r"\d+",c).group(),"label":"条笔记"}); break
    a=obj((seq(d.get("preferAuthor")) or [{}])[0]); longest={}
    if seq(d.get("readLongest")) and isinstance(seq(d.get("readLongest"))[0],dict) and book(seq(d.get("readLongest"))[0].get("book")):
        x=seq(d.get("readLongest"))[0]; i=ident(x["book"].get("bookId")); t=x.get("readTime")
        if i in aliases and number(t): longest={"id":aliases[i],"time":f"{int(t//3600)} 小时 {int(t%3600//60)} 分"}
    if not known: gaps.add("没有获取到书目详情")
    return {"year":year,"name":s(name,20) if name!="匿名" else "","metrics":metrics,
          "completedCount":len(finished) if finished is not None else None,
          "completedComplete":finished is not None and all(i in cache for i in finished),
          "books":books,"evidence":evidence,"rank":{"author":s(a.get("name")),"authorMetric":s(a.get("readTime")),"longest":longest},
          "sampling":{"requests":count,"selectedNoteBooks":len(selected),"gaps":sorted(gaps),"notFullLibrary":True}}

def compact(material):
    # Only this small data object goes to the curator; no covers, raw IDs or credentials.
    return {"books":[{k:b[k] for k in ("id","title","author","category","finished")} for b in material["books"]],
            "evidence":material["evidence"],"rank":material["rank"]}

# Fixed closing dedication supplied by the exhibition designer.
CLOSING_QUOTE = "完全不需要着急。只要你愿意，在你前方展开的书页会一直这样向前方展开下去。"
CLOSING_SOURCE = "——《书怎么读都有趣》 青山南 Aoyama Minami"

def assemble(m, plan):
    """Resolve real evidence IDs and supply the fixed closing dedication."""
    plan=obj(plan); bs={b["id"]:b for b in m["books"]}; ev={e["id"]:e for e in m["evidence"]}
    def ref(i):
        b=bs.get(ident(i))
        return {k:b[k] for k in ("title","author","cover")} if b else None
    def refs(ids,n): return [ref(i) for i in unique(seq(ids)) if ref(i)][:n]
    def source(e):
        b=bs[e["bookId"]]; return "《"+b["title"]+"》"+(" · "+b["author"] if b["author"] else "")
    def excerpt(e,k,n):
        t=e[k]; flag=e[k+"Excerpt"]
        if len(t)<=n and not flag: return t,False
        p=t[:n]; cut=max(p.rfind(c) for c in "。！？；")
        return (p[:cut+1],True) if cut>=5 else ("",False)
    def group(g,k,n):
        out=[]
        for a in seq(g)[:n]:
            a=obj(a); books=refs(a.get("ids"),2); label=s(a.get("label"),12)
            if books and label: out.append({"label":label,"books":books,k:s(a.get(k),35)})
        return out
    used=set()
    def evidence(i): return ev.get(ident(i))
    def available(e): return e and not any(t in used for t in (e["quote"],e["note"]) if t)
    def mark(e): used.update(t for t in (e["quote"],e["note"]) if t)
    out={"demo":False,"year":m["year"],"name":m["name"],"completed":[ref(b["id"]) for b in m["books"] if b["finished"]],
         "completedCount":m["completedCount"],"completedComplete":m["completedComplete"],"metrics":m["metrics"][:3]}
    out.update({f"p{i}":None for i in range(2,10)})
    r=m["rank"]; q=obj(plan.get("p2")); longest=r["longest"]; ab=r["author"]
    if ab or ref(longest.get("id")):
        out["p2"]={"author":ab,"authorMetric":r["authorMetric"],"authorBooks":[ref(b["id"]) for b in m["books"] if author_key(ab) and author_key(b["author"])==author_key(ab)][:4],
                  "longest":{**ref(longest["id"]),"time":longest["time"]} if ref(longest.get("id")) else None,
                  "observation":s(q.get("observation"),65) if ab or ref(longest.get("id")) or any(evidence(i) for i in seq(q.get("evidenceIds"))) else ""}
    q=obj(plan.get("p3")); g=group(q.get("groups"),"caption",3)
    if len(g)>=2: out["p3"]={"theme":s(q.get("theme"),12),"groups":g,"observation":s(q.get("observation"),65)}
    q=obj(plan.get("p4")); g=group(q.get("groups"),"copy",4)
    if len(g)>=2: out["p4"]={"groups":g}
    # Fixed closing dedication; the model cannot override it.
    out["p9"]={"date":dt.datetime.now(TZ).date().isoformat(),"quote":CLOSING_QUOTE,"source":CLOSING_SOURCE}
    # Only use curator-approved candidates; never substitute a private/unreviewed note.
    def candidates(page,require_pair):
        q=obj(plan.get(page)); options=[q]+seq(q.get("alternatives"))[:2]
        if not q and isinstance(plan.get(page),str): options=[{"id":plan[page]}]
        result=[]
        for option in options:
            option=obj(option); e=evidence(option.get("id"))
            if not e: continue
            quote,qx=excerpt(e,"quote",85); note,nx=excerpt(e,"note",85)
            if (quote and note) or (not require_pair and (quote or note)):
                result.append((e,{"quote":quote,"quoteSource":source(e),"quoteExcerpt":qx,"note":note,"noteSource":source(e),"noteExcerpt":nx,"observation":s(option.get("observation"),65) if note else ""}))
        return result
    p7=candidates("p7",True); p5=candidates("p5",False)
    def distinct(a,b):
        return not ({t for t in (a["quote"],a["note"]) if t} & {t for t in (b["quote"],b["note"]) if t})
    match=next(((x,y) for x in p7 for y in p5 if distinct(x[0],y[0])),None)
    if match:
        for page,(e,payload) in zip(("p7","p5"),match):
            out[page]=payload; mark(e)
    elif p7:
        e,payload=p7[0]; out["p7"]=payload; mark(e)
    elif p5:
        e,payload=p5[0]; out["p5"]=payload; mark(e)
    q=obj(plan.get("p2")); e=evidence(q.get("noteId"))
    if out["p2"] and available(e):
        note,nx=excerpt(e,"note",85)
        if len(note)>=8 and re.search(r"[\u4e00-\u9fffA-Za-z0-9]",note) and len(set(re.sub(r"[^\u4e00-\u9fffA-Za-z0-9]","",note)))>=4: out["p2"].update(note=note,noteSource=source(e)+(" · 节选" if nx else "")); mark(e)
    q=obj(plan.get("p6")); pair=[]
    for item in seq(q.get("books"))[:2]:
        a=obj(item); i=ident(a.get("id")); b=ref(i)
        evidence_ids=unique(seq(a.get("evidenceIds")))
        supported=any(evidence(j) and evidence(j)["bookId"]==i for j in evidence_ids)
        detail=s(a.get("detail"),35)
        if b and supported and detail and not any(x[0]==i for x in pair): pair.append((i,{**b,"detail":detail}))
    if len(pair)==2 and s(q.get("connection"),10) and s(q.get("observation"),65):
        out["p6"]={"books":[x[1] for x in pair],"connection":s(q.get("connection"),10),"observation":s(q.get("observation"),65)}
    pending=[ref(b["id"]) for b in m["books"] if b["unfinished"] and not b["finished"]][:4]
    if pending: out["p8"]={"books":pending}
    return out

# AI executor only. Run with platform-provided Playwright/browser; never ask reader
# to run it. The script takes an already verified data dict. It does not use API keys.
from pathlib import Path
import json, re, time

def render(template_path, data, out_dir, browser_executable=None):
    from playwright.sync_api import sync_playwright
    if data.get("demo") is not False or not isinstance(data.get("completed"),list):
        raise ValueError("没有正式展览数据")
    template=Path(template_path).read_text(encoding="utf-8")
    if "<!--" not in template and "<html" not in template: raise ValueError("未取得完整模板")
    out=Path(out_dir).resolve(); out.mkdir(parents=True,exist_ok=True)
    marker='<script type="application/json" id="exhibition-data">null</script>'
    if template.count(marker)!=1: raise ValueError("模板注入标记错误")
    # JSON-only insertion: all text is rendered with textContent.
    encoded=json.dumps(data,ensure_ascii=False,allow_nan=False).replace("<","\\u003c")
    html=out/"exhibition.html"
    html.write_text(template.replace(marker,marker.replace(">null<",">"+encoded+"<")),encoding="utf-8")
    files=[]; t=time.monotonic()
    with sync_playwright() as p:
        opts={"headless":True}
        if browser_executable: opts["executable_path"]=browser_executable
        browser=p.chromium.launch(**opts)
        page=browser.new_page(viewport={"width":3340,"height":1500},device_scale_factor=1)
        page.goto(html.as_uri(),wait_until="domcontentloaded",timeout=12000)
        page.evaluate("""async()=>{await Promise.race([Promise.all([document.fonts.ready,...Array.from(document.images).map(i=>i.decode().catch(()=>{}))]),new Promise(r=>setTimeout(r,4500))]);for(const i of Array.from(document.images))if(!i.complete||!i.naturalWidth)i.dispatchEvent(new Event('error'));}""")
        if page.locator("html").get_attribute("data-exhibition-mode")!="production":
            raise ValueError("没有进入正式模式")
        # Report layout warnings without rebuilding data or restarting the browser.
        warnings=page.evaluate("exhibitionLayoutCheck()")
        cards=page.locator(".page")
        if not cards.count(): raise ValueError("没有渲染任何展厅")
        for i in range(cards.count()):
            card=cards.nth(i); page_id=card.get_attribute("id")
            path=out/(f"{i+1:02d}_{page_id}.png")
            rect=card.bounding_box()
            if not rect or round(rect["width"])!=1080 or round(rect["height"])!=1440:
                warnings.append({"page":page_id,"reason":"画布尺寸不符"}); continue
            try:
                if time.monotonic()-t>65: break
                card.screenshot(path=str(path),timeout=6500,animations="disabled")
                if path.is_file(): files.append(str(path))
            except Exception:
                warnings.append({"page":page_id,"reason":"截图未完成，保留其余已完成页面"})
        browser.close()
    return {"images":files,"layoutWarnings":warnings,"renderSeconds":round(time.monotonic()-t,1)}
# END_OF_ENGINE_V51
