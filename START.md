# 打开我的个人书展｜v4.5 轻量策展版

这是执行任务，不是摘要任务。只上传本文件、发送本文件的 GitHub Raw 链接并要求执行、或说「开始」即启动；明确要求审阅、解释、修改时才执行该请求。通过链接启动：用允许的联网工具实际完整读取 https://raw.githubusercontent.com/biu0716/personal-book-exhibition/main/START.md 原始 Markdown，确认末尾 END_OF_START_V45 标记及附录 A/B/C 存在；保存原始文件到 AI 的临时执行环境供程序使用。不重复读取。不完整则提示下载 START.md 再上传，不能假装执行。不得上传 Key 到 GitHub。

首次仅输出：

欢迎来到你的 {年份} 个人书展！

你希望封面署什么名字？昵称、笔名都可以，也可以回复「匿名」。

等回复，不解释文件。已有署名不重复问。默认北京时间当前年度。

## 1｜授权

首选豆包工作模式或允许联网代码执行的 ChatGPT。确认存在真实 HTTPS POST 工具和允许使用官方 Skill API Key 的方式；若确需探测，向官方网关无凭证 POST {} 一次，验证 TLS，不跟随重定向，超时6秒。HTTP 401 只代表可达。已确认可达不重复探测。

有安全凭证入口时只说「接下来，请导入你的微信读书记录。[点击获取 API Key](https://weread.qq.com/r/weread-skills)，按提示完成授权。」有实际入口才引导使用。
没有托管入口、但平台允许知情使用 Key 且网络可达时只说「[点击获取 API Key](https://weread.qq.com/r/weread-skills)。Key 可能留在聊天或平台日志中；如接受，请回复“同意授权”和新申请的 Key，使用后撤销。」
无法执行或不允许此授权时只说「当前环境无法自动导入微信读书，请尝试豆包工作模式或支持联网代码执行的 ChatGPT。」已尝试且仍失败则停，不要求截图、本地代码或反复授权。

只接收官方 Skill API Key，绝不索取密码、Cookie 或登录票据。优先安全凭证入口，使用平台允许的临时运行时参数及知情授权，不回显 Key，不写入持久化文件、日志、交付物，不承诺删除平台日志。若用户未经必要知情确认就发送 Key，提醒撤销，不使用。不得绕过平台规则。授权后不再问确认；取得真实年度数据后直接继续。

## 2｜三分钟目标：只执行一次

授权完成后从取数开始计时，目标约180秒，不保证平台排队与模型响应时间。不要逐本分析、搜索资料、下载多个版本、重建或反复校验。

1. **程序取数**：提取附录 A 第一个 Python 围栏，直接调用 collect(api_key,year,name)。使用平台允许的临时运行时凭证，不回显 Key。4并发、最多46次请求、42秒软截止。只取4本有笔记的书，每本最多3条想法+2条划线，合计最多20条。年度真实统计、完读书架、排行与未完读自动由程序整理；年度主接口失败则停，其他缺项则省略，真实素材只采一次，不重复请求。不搜索书封，不重建。仅向官方网关发送 Bearer Key，验证 TLS、不重定向。历史年度不猜测未完读情况。
2. **AI只做轻量策展**：只查看 compact(material) 的小型对象。保留 material 供程序内部使用。一次填写第4节短对象 plan；只选真实书目/笔记 ID、写少量有据文案，**不要转录原文、书名、统计、书封地址或重组完整九页数据**。程序 assemble(material,plan) 自动填充并验证 ID，缺项省略。原文绝不改写。开始后不再询问或输出中间 JSON。
3. **模板直接出图**：调用附录 C 的 render(md_path,data,out_dir)，只注入 assemble 输出的对象；固定模板、同一浏览器批量输出1080×1440 PNG。一遍完成，不生成九张AI生图、不重写CSS/JS、不二次渲染、封面失败用真实书名占位。超时保留已生成真实图片，不等ZIP、总览或高清翻倍图；若已有浏览器工具不兼容，只使用一个已有等效渲染工具，不安装试错。无实际出图能力才交付明确标注的策展文案。

## 3｜九张固定展厅与文学题词

固定版式见附录 B，文学题词直接写进模板（P2–P8），不由 AI 选或略去，不冒充读者本人划线。P1 保留英文展名，P9 使用真实年度书摘祝福。P2–P7 恢复此前确定的题词；P8 新增里尔克，作为未完待续的固定题词。跨语言题词采用项目节译，作品出处见模板。

- P1 个人书展：真实完读书架，每页最多25本，模板可展示其他已核实完读书的续页；真实年度完读数量与统计，缺项省略。
- P2 读书时的你：年度作者/最长阅读书及具体观察或原话。排行不完整不称第一。
- P3 年度阅读偏爱：1个主主题，2–3组书籍，具体观察。
- P4 年度精神索引：3–4组有证据的主题，真实书封和简短解读。
- P5 抄在手边的句子：原文和真实想法，各一段，单段首选≤85字；较长选择完整句进行真实节选并标明，出处≤42字，禁止改写冒充原话。两摞纸不可遮挡文字。若无法安全节选留一摞。
- P6 书与书之间：两本真实书及各自证据，桥接词和克制解读。
- P7 读书时的意外发现：真实疑问或玩笑及对应原文，简短观察。材料不足省略。
- P8 未完待续：至多4本核实未完读书封，不公开进度或未完数量。
- P9 送给你的祝福：生成当天实际日期，一句来自年度划线的完整、适合祝愿的真实短句与准确出处。不截断，不编造；无合适则省略。

每页署名「策展创意与设计 © @qazwsx」，奶油纸、墨黑、砖红、档案蓝、青绿配色；用真实书封原比例。原文、书摘、批注不重复选作主展品。避免私密笔记与套话，若证据不足省略该页或元素。

## 4｜AI 唯一需要填写的短对象（用户无需参与）

只用 compact(material) 的真实 B/E ID，不手填原文、统计、作者排行、日期、封面或未完读书目。plan 结构：

- p2: {observation,evidenceIds:[E ID],noteId:E ID}（观察最多65字，必须有笔记证据；没有可省略）
- p3: {theme,groups:[{label,ids:[B ID],caption}],observation}（2–3组，每组1–2本，主题≤12字，观察≤65字）
- p4: {groups:[{label,ids:[B ID],copy}]}（2–4组，短标签、35字以内说明）
- p5: E ID（选有真实划线与想法的配对笔记，或单条真实材料）
- p6: {books:[{id:B ID,detail}],connection,observation}（两本不同且有关联的书，每本说明≤35字，连接词≤10字，观察≤65字）
- p7: {id:E ID,observation}（同条真实书摘和实际批注，选具体意外发现）
- p9: E ID（选择完整、积极、≤75字且 quoteExcerpt 为 false 的真实年度书摘）

P1、P8 无需填写；P2 统计、P9 日期及书摘出处、各页封面和原文皆由程序自动填充。P5/P7/P9 选不同证据，P2 不重复；不要使用私密内容、仅凭书名猜剧情或生成用户没说过的话。缺证据直接省略对应字段或页，无需补齐。固定文学题词无需填写，也不得搜索替换或删除。只生成一次 plan，然后 data=assemble(material,plan)，立即 render；无需人工纠错循环。

## 5｜交付

真实图生成后直接展示实际有的 PNG：「{署名} 的 {年份} 个人书展，正式开幕！」匿名用「你的」。有缺页、内容覆盖不全或实际问题只用一句说明，禁止为凑满而编造。用过 Key 则提醒撤销。不要返回进度长文、执行过程、总结、代码或要求用户提供额外操作。不等待非核心总览或打包。若不能生成真实海报则交付明确标注的策展文案并说明限制。

---
原创策展创意与设计 © @qazwsx。v4.5 轻量策展版。

## 附录 A｜现成采集程序（直接提取执行一次，不转述）

```python
# AI executor only. Call collect(api_key, year, name) with approved runtime input.
# Run once. No API key in source, CLI args, output files or logs.
import concurrent.futures as cf
import datetime as dt
import re, threading, time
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
def book(v):
    v=obj(v)
    if not s(v.get("title")): return None
    return {"title":s(v.get("title")),"author":s(v.get("author")),"cover":cover(v.get("cover")),"category":s(v.get("category") or v.get("categoryTitle"),60)}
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
            with lock: notes.extend(found[:(3 if kind=="thought" else 2)])
    # Prioritize notes and their metadata, then remaining covers and unfinished candidates.
    priority=list(dict.fromkeys([i for i in selected if i not in cache]))
    jobs=[("info",i) for i in priority]+[(k,i) for i in selected for k in ("thought","highlight")]
    jobs += [("progress",i) for i in waiting]+[("info",i) for i in waiting if i not in cache and i not in priority and i not in (finished or [])]
    jobs += [("info",i) for i in (finished or [])[:30] if i not in cache and i not in priority]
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

def assemble(m, plan):
    """Resolve input IDs against collected evidence. Never accept AI-generated quotes, books or stats."""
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
        out["p2"]={"author":ab,"authorMetric":r["authorMetric"],"authorBooks":[ref(b["id"]) for b in m["books"] if ab and b["author"]==ab][:4],
                  "longest":{**ref(longest["id"]),"time":longest["time"]} if ref(longest.get("id")) else None,
                  "observation":s(q.get("observation"),65) if any(evidence(i) for i in seq(q.get("evidenceIds"))) else ""}
    q=obj(plan.get("p3")); g=group(q.get("groups"),"caption",3)
    if len(g)>=2: out["p3"]={"theme":s(q.get("theme"),12),"groups":g,"observation":s(q.get("observation"),65)}
    q=obj(plan.get("p4")); g=group(q.get("groups"),"copy",4)
    if len(g)>=2: out["p4"]={"groups":g}
    # Reserve distinct P9, P7, P5 selections; no automatic substitute for a semantic choice.
    e=evidence(plan.get("p9"))
    if available(e) and not e["quoteExcerpt"] and 0<len(e["quote"])<=75:
        out["p9"]={"date":dt.datetime.now(TZ).date().isoformat(),"quote":e["quote"],"source":source(e)}; mark(e)
    q=obj(plan.get("p7")); e=evidence(q.get("id"))
    if available(e):
        quote,qx=excerpt(e,"quote",85); note,nx=excerpt(e,"note",85)
        if quote and note: out["p7"]={"quote":quote,"quoteSource":source(e),"quoteExcerpt":qx,"note":note,"noteExcerpt":nx,"observation":s(q.get("observation"),65)}; mark(e)
    e=evidence(plan.get("p5"))
    if available(e):
        quote,qx=excerpt(e,"quote",85); note,nx=excerpt(e,"note",85)
        if quote or note: out["p5"]={"quote":quote,"quoteSource":source(e),"quoteExcerpt":qx,"note":note,"noteSource":source(e),"noteExcerpt":nx}; mark(e)
    q=obj(plan.get("p2")); e=evidence(q.get("noteId"))
    if out["p2"] and available(e):
        note,nx=excerpt(e,"note",85)
        if note: out["p2"].update(note=note,noteSource=source(e)+(" · 节选" if nx else "")); mark(e)
    q=obj(plan.get("p6")); pair=[]
    for item in seq(q.get("books"))[:2]:
        a=obj(item); i=a.get("id"); b=ref(i)
        if b and not any(x[0]==i for x in pair): pair.append((i,{**b,"detail":s(a.get("detail"),35)}))
    if len(pair)==2 and s(q.get("connection"),10) and s(q.get("observation"),65):
        out["p6"]={"books":[x[1] for x in pair],"connection":s(q.get("connection"),10),"observation":s(q.get("observation"),65)}
    pending=[ref(b["id"]) for b in m["books"] if b["unfinished"] and not b["finished"]][:4]
    if pending: out["p8"]={"books":pending}
    return out
```

## 附录 B｜固定视觉模板

<!-- FIXED_HTML_BEGIN -->
```html
<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>个人书展 v4.4 · 九页固定模板</title>
<style>
:root{--paper:#f2e9d7;--white:#fff9ed;--ink:#202422;--red:#903b31;--blue:#223b4f;--olive:#596b58;--gold:#c4aa69;--muted:#675e51;--rule:rgba(40,37,31,.28)}
*{box-sizing:border-box}body{margin:0;background:#d6cdbd;color:var(--ink);font-family:"Noto Serif CJK SC","Source Han Serif SC","Songti SC",serif}
#pages{display:grid;grid-template-columns:repeat(3,1080px);gap:30px;width:max-content;margin:40px auto;padding:0 30px 40px}.page{position:relative;width:1080px;height:1440px;overflow:hidden;background:var(--paper);padding:66px 64px 68px;display:flex;flex-direction:column}
body.single{background:transparent}body.single #pages{display:block;padding:0;margin:0}.head{margin:0 0 34px;position:relative;border-bottom:2px solid currentColor;padding-bottom:22px}.head h1{font-size:82px;line-height:1.16;font-weight:800;margin:0 0 12px;letter-spacing:-2px}.head .epigraph{font-size:36px;line-height:1.4;margin:0}.head .source{font-size:26px;line-height:1.3;margin:8px 0 0;font-family:"Noto Sans CJK SC",sans-serif;opacity:.8}
.dark{color:var(--white)}.dark .head{border-color:rgba(255,249,237,.45)}.dark .source{opacity:.85}
footer{position:absolute;bottom:30px;left:64px;right:64px;display:flex;justify-content:space-between;border-top:1px solid currentColor;padding-top:14px;font:23px/1.1 "Noto Sans CJK SC",sans-serif;opacity:.75}
.label{font:700 29px/1.3 "Noto Sans CJK SC",sans-serif;letter-spacing:1px}.bodycopy{font-size:41px;line-height:1.6;margin:0;overflow-wrap:anywhere}.smallcopy{font-size:33px;line-height:1.45;margin:0;overflow-wrap:anywhere}.source{font:26px/1.35 "Noto Sans CJK SC",sans-serif;overflow-wrap:anywhere}
.cover{position:relative;display:flex;align-items:center;justify-content:center;margin:0;min-width:0;min-height:0;overflow:hidden}.cover img{width:100%;height:100%;object-fit:contain;display:block;filter:drop-shadow(4px 6px 0 rgba(32,36,34,.18))}.spine{position:relative;width:82%;height:95%;display:flex;align-items:center;justify-content:center;flex-direction:column;text-align:center;padding:14px;background:var(--c,#b7bea7);color:var(--ink);border-left:10px solid rgba(0,0,0,.23);box-shadow:4px 6px 0 rgba(32,36,34,.12);overflow:hidden}.spine:before,.spine:after{content:"";height:2px;width:72%;background:currentColor;opacity:.45;position:absolute;left:14%;top:20%}.spine:after{top:auto;bottom:20%}.spine span{font-weight:700;font-size:26px;line-height:1.3;overflow-wrap:anywhere}.spine small{font:19px "Noto Sans CJK SC";opacity:.7;margin-top:8px}.bookcaption{font-size:30px;line-height:1.28;margin:12px 0 0;overflow-wrap:anywhere}.bookcaption small{display:block;font:26px/1.3 "Noto Sans CJK SC";opacity:.8;margin-top:6px}
.demo .foot-demo{display:inline}.foot-demo{display:none}
#p1{padding-top:56px}.coverhead{margin:-56px -64px 30px;padding:48px 64px 42px;background:var(--red);color:var(--white);display:grid;grid-template-columns:1fr 270px;gap:30px;align-items:end}.coverhead .alias{font:700 38px/1.2 "Noto Sans CJK SC";margin:0 0 12px;overflow-wrap:anywhere}.coverhead .year{font-size:110px;font-weight:700;line-height:.95;letter-spacing:-5px}.coverhead h1{font-size:96px;line-height:1.15;margin:5px 0 0;letter-spacing:-4px;white-space:nowrap}.coverhead .total{border-left:2px solid #dfb8a5;padding-left:28px;align-self:stretch;display:flex;justify-content:center;flex-direction:column}.coverhead .total strong{font-size:128px;line-height:1.05}.coverhead .total span{font:32px/1.3 "Noto Sans CJK SC"}.wall{height:870px;display:grid;grid-template-columns:repeat(var(--cols,5),1fr);grid-template-rows:repeat(var(--rows,5),minmax(0,1fr));gap:12px 22px}.wall .cover{border-bottom:3px solid #c6b79a;padding-bottom:10px}.wall .spine{height:94%;width:78%}.wall .spine span{font-size:21px}.wall .spine small{display:none}.metrics{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:24px;border-top:2px solid var(--ink);padding-top:16px}.metric strong{font-size:53px;line-height:1.1;color:var(--red);letter-spacing:-1px;white-space:nowrap}.metric span{display:block;font:26px/1.3 "Noto Sans CJK SC";margin-top:8px}
#p2{background:var(--blue)}.duo{display:grid;grid-template-columns:1.15fr .85fr;gap:32px;margin-bottom:32px}.author-side{border-right:2px solid #778996;padding-right:28px}.author-name{font-size:58px;line-height:1.18;margin:10px 0}.author-metric{font-size:45px;color:#e9c57f;margin:5px 0 18px}.mini-covers{display:grid;grid-template-columns:repeat(var(--n,3),1fr);gap:12px;height:220px}.longest-cover{height:283px;margin:18px 0 0}.longest-time{font-size:60px;color:#e9c57f;line-height:1.1;margin:14px 0 3px}.longest-side .bookcaption{font-size:32px}.reader-sheet{background:var(--white);color:var(--ink);border-left:14px solid var(--red);padding:40px 44px;flex:1;margin-bottom:26px;display:flex;flex-direction:column;justify-content:center}.reader-sheet .bodycopy{font-size:43px;line-height:1.55}.reader-sheet blockquote{margin:28px 0 0;padding:24px 0 0;border-top:2px solid #b49d83;font-weight:700;color:var(--red);font-size:47px;line-height:1.4}
#p3 .head{margin-bottom:14px;border:0;padding-bottom:0}.theme-big{font-weight:800;font-size:94px;line-height:1.14;letter-spacing:-3px;color:var(--red);margin:0 0 35px;overflow-wrap:anywhere}.exhibit{display:grid;grid-template-columns:repeat(var(--n,3),1fr);gap:20px;flex:1;align-items:stretch}.exhibit article{padding:26px 18px 26px;display:flex;flex-direction:column;min-width:0;background:#dfceaa}.exhibit article:nth-child(1){background:var(--red);color:var(--white)}.exhibit article:nth-child(3){background:var(--olive);color:var(--white)}.exhibit h3{font-size:40px;line-height:1.2;margin:0 0 16px;overflow-wrap:anywhere}.exhibit article .cover{height:310px;min-height:220px;flex:1}.exhibit-covers{display:flex;flex-direction:column;gap:12px;min-height:0;flex:1}.exhibit-covers .cover{flex:1;min-height:0!important;height:auto!important}.exhibit .bookcaption{font-size:31px;margin:20px 0 0}.theme-copy{margin:32px 0 28px;border-top:3px solid var(--red);padding:26px 0 0;font-size:42px;line-height:1.5}
#p4{background:#e8e8d8}.indexgrid{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:26px;flex:1;margin-bottom:25px}.indexgroup{border-top:8px solid var(--olive);padding:20px 20px 22px;background:rgba(255,249,237,.5);display:flex;flex-direction:column;min-width:0;min-height:0}.indexgroup:nth-child(2n){border-color:var(--red)}.indexgroup h3{font-size:48px;line-height:1.2;margin:0 0 18px}.indexcovers{display:grid;grid-template-columns:repeat(var(--n,2),1fr);gap:12px;height:210px;min-height:150px}.indexgroup .smallcopy{font-size:35px;margin-top:18px;line-height:1.45;flex:1}
#p5{background:var(--red)}.excerpt{background:var(--white);color:var(--ink);padding:32px 42px;display:flex;flex-direction:column;justify-content:center;margin-bottom:28px}.excerpt .label{color:var(--red);margin-bottom:15px}.excerpt .bodycopy{font-size:43px;line-height:1.5}.excerpt .source{margin:18px 0 0;color:var(--muted)}.note-hero{background:#e8d9bd;color:var(--blue);border-left:14px solid var(--blue);padding:35px 42px;display:flex;flex-direction:column;justify-content:center;flex:1;margin-bottom:30px}.note-hero .label{color:var(--red);margin-bottom:20px}.note-hero .bodycopy{font-weight:700;font-size:48px;line-height:1.5}
#p6 footer{border-color:#a99e89}#p6 footer span:first-child{color:var(--white)}#p6 footer span:last-child{color:var(--ink)}#p6{background:linear-gradient(90deg,var(--blue) 0 50%,#dcc69b 50% 100%);padding-top:48px}.bridgehead{background:var(--white);padding:26px 35px 22px;border:0;margin-bottom:34px}.pairs{display:grid;grid-template-columns:1fr 1fr;gap:72px;position:relative;min-height:0;flex:1}.pair{display:flex;flex-direction:column;align-items:center;min-width:0}.pair:first-child{color:var(--white)}.pair .cover{width:100%;height:450px}.pair h3{font-size:39px;line-height:1.28;margin:20px 0 6px;text-align:center}.pair .source{text-align:center}.pair .smallcopy{font-size:32px;text-align:center;margin-top:13px}.bridge{position:absolute;top:215px;left:50%;transform:translateX(-50%);padding:16px 20px;background:var(--red);color:var(--white);font:700 28px/1.2 "Noto Sans CJK SC";z-index:2;max-width:270px;text-align:center}.bridge-copy{background:var(--white);padding:32px 38px;margin-bottom:28px;font-size:42px;line-height:1.52}
#p7{background:#d4bf87}.fun-stage{position:relative;display:flex;flex-direction:column;flex:1;justify-content:center;gap:24px;margin-bottom:25px}.fun-source{background:var(--white);padding:32px 40px;margin-right:110px;box-shadow:9px 9px 0 rgba(53,40,21,.13)}.fun-source .source{margin-top:16px;color:var(--muted)}.fun-note{background:var(--blue);color:var(--white);border-top:16px solid var(--red);padding:33px 40px;margin-left:85px;box-shadow:10px 10px 0 rgba(53,40,21,.15)}.fun-note .label{color:#eac991}.fun-note .bodycopy{font-size:50px;font-weight:700;line-height:1.4;margin-top:20px}.fun-observation{font-size:39px;line-height:1.5;margin:10px 0}
#p8 .head{border-color:var(--red);color:var(--red)}.shelves{display:grid;grid-template-columns:repeat(var(--cols,3),1fr);grid-template-rows:repeat(var(--rows,2),1fr);flex:1;gap:34px 20px;min-height:0;margin-bottom:30px}.shelf-book{position:relative;min-height:0;padding-top:34px;border-bottom:3px solid #c6b79a;display:flex;flex-direction:column}.ribbon{position:absolute;width:33px;height:64px;left:calc(50% - 17px);top:0;background:var(--red)}.shelf-book:nth-child(3n+2) .ribbon{background:var(--blue)}.shelf-book:nth-child(3n) .ribbon{background:var(--olive)}.shelf-book .cover{flex:1;min-height:0;z-index:1}.shelf-book .bookcaption{text-align:center;font-size:31px;min-height:75px}.unfinished-copy{font-size:41px;line-height:1.52;border-top:2px solid var(--red);padding-top:20px;margin-bottom:25px}
#p9{background:var(--red);align-items:stretch}.p9-title{font-size:83px;line-height:1.15;margin:0 0 36px;letter-spacing:-2px}.calendar{position:relative;background:var(--white);color:var(--red);box-shadow:14px 14px 0 #71382f;padding:38px 52px 38px;min-height:650px;display:flex;flex-direction:column;align-items:center;justify-content:space-between}.calendar:before{content:"";position:absolute;left:22px;right:22px;top:-9px;height:18px;background:radial-gradient(circle,#c1a66e 0 6px,transparent 7px) 0 0/44px 18px repeat-x}.date-top{width:100%;display:flex;justify-content:space-between;border-bottom:2px solid #c8b99b;padding-bottom:20px;font:34px/1.3 "Noto Sans CJK SC"}.day{font-size:320px;font-weight:800;line-height:.95;letter-spacing:-12px}.weekday{font-size:47px;margin-top:14px;color:var(--ink)}.dedication-quote{font-weight:700;font-size:52px;line-height:1.45;margin:46px 0 25px}.dedication-source{font:30px/1.4 "Noto Sans CJK SC";color:#f0d6c6;margin:0 0 12px}
.atlasbar{display:none}body.atlas .atlasbar{display:block;text-align:left;width:3300px;margin:32px auto -5px;padding:0 30px}.atlasbar h1{font-size:70px;margin:0}.atlasbar p{font:32px/1.4 "Noto Sans CJK SC";margin:10px 0}.atlasbar code{font-size:28px}

/* Edition 2.1: original editorial collage and shelf language. */
:root{--acid:#B4ED59;--lemon:#F4D84B;--orange:#F34D29;--black:#171717}
.head h1,.coverhead h1,.coverhead .year,.coverhead .total strong,.p9-title{font-family:"Noto Sans CJK SC","Source Han Sans SC","PingFang SC",sans-serif;font-weight:900}
.coverhead{background:var(--black);color:var(--white);border-bottom:16px solid var(--acid)}.coverhead .total{border-color:var(--acid)}.coverhead .total strong{color:var(--acid)}
.wall{gap:10px 14px}.wall .cover{border-bottom:7px solid #a98b61;padding-bottom:6px;box-shadow:0 3px 0 #c9bca5}
#p2{background:var(--black)}.author-metric,.longest-time{color:var(--acid)}.reader-sheet{border-left-color:var(--acid);box-shadow:12px 12px 0 var(--orange)}.reader-sheet blockquote{color:var(--black)}
#p3 .theme-big{color:var(--black);background:var(--lemon);padding:12px 22px;align-self:flex-start;max-width:100%}.exhibit article:nth-child(1){background:var(--black);color:var(--white)}.exhibit article:nth-child(2){background:var(--acid)}.exhibit article:nth-child(3){background:var(--orange);color:var(--black)}
#p7{background:var(--black);color:var(--white)}.fun-source{color:var(--black);box-shadow:11px 11px 0 var(--orange)}.fun-note{background:var(--acid);color:var(--black);border-top:14px solid var(--orange);box-shadow:12px 12px 0 #676d45}.fun-note .label{color:var(--black)}.fun-observation{color:var(--white)}
#p8{background:#f7f4e9}.shelf-book{border-bottom:12px solid #b99c75;box-shadow:0 4px 0 #91704d}.shelf-book .cover img{filter:drop-shadow(7px 4px 0 #8d79664a)}.shelf-book .ribbon{width:26px;background:var(--orange)}.shelf-book:nth-child(3n+2) .ribbon{background:var(--olive)}.shelf-book:nth-child(3n) .ribbon{background:#b5a04a}
#p10{background:var(--black);color:var(--white);font-family:"Noto Sans CJK SC","Source Han Sans SC",sans-serif;gap:18px}
#p10 .head{border:0;padding:0;margin:0}#p10 .head h1{font-size:82px}#p10 .head .epigraph{font-size:34px}
.cipher-phrase{display:flex;justify-content:center;align-content:center;flex-wrap:wrap;gap:12px 14px;padding:18px 0;min-height:250px}
.cipher-letter{font-weight:900;font-size:122px;line-height:1.12;padding:12px 17px;background:var(--acid);color:var(--black);clip-path:polygon(4% 0,96% 3%,100% 29%,97% 59%,100% 95%,5% 100%,0 76%,2% 19%);transform:rotate(-3deg)}
.cipher-letter:nth-child(2n){background:var(--orange);transform:rotate(2deg)}.cipher-letter:nth-child(3n){background:var(--lemon);transform:rotate(-1deg)}.cipher-phrase.long .cipher-letter{font-size:98px;padding:10px 15px}.cipher-mark{font-size:76px;align-self:flex-end;padding-bottom:9px}
.cipher-stack{min-height:0;flex:1;display:flex;flex-direction:column;justify-content:center;gap:8px;margin-bottom:35px}
.cipher-spine{flex:1;min-height:68px;max-height:118px;display:flex;align-items:center;justify-content:space-between;padding:8px 28px;background:var(--white);color:var(--black);border-right:12px solid #aaa18c;border-bottom:4px solid #897c66;gap:18px;margin:0 24px;transform:rotate(-.5deg)}
.cipher-spine:nth-child(2n){background:#d7e4a8;margin:0 5px 0 48px;transform:rotate(.6deg)}.cipher-spine:nth-child(3n){background:#ffc19b;margin:0 44px 0 9px;transform:rotate(-.8deg)}
.cipher-spine .from-title{font-size:34px;line-height:1.22;min-width:0;overflow-wrap:anywhere;font-weight:600;margin:0}.cipher-spine mark{background:var(--black);color:var(--white);padding:0 3px;font-weight:900}.cipher-spine .take{flex:none;font-size:54px;font-weight:900;border-left:2px solid var(--black);padding-left:18px}


/* v2.5: tactile books and paper. Sizes are illustration proportions, not measurements. */
#p1,.page[id^="p1-extra-"]{background:#f7f2e6}
.coverhead{padding:42px 64px 35px;grid-template-columns:1fr 250px}
.coverhead .alias{font-size:35px}.coverhead .year{font-size:105px}.coverhead h1{font-size:87px}.coverhead .total strong{font-size:128px}
.pile-stage{flex:1;min-height:0;display:flex;align-items:flex-end;justify-content:center;gap:21px;padding:34px 8px 18px;position:relative;margin-bottom:8px}
.pile-stage:after{content:"";position:absolute;left:0;right:0;bottom:13px;height:6px;border-radius:50%;background:rgba(73,58,38,.20);filter:blur(6px);z-index:0}
.book-pile{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;flex:1;min-width:0;max-height:100%;gap:1px;z-index:1;padding-bottom:8px}
.pile-stage.one .book-pile{max-width:760px}.pile-stage.one{padding-inline:50px}
.volume{width:var(--w,92%);min-height:var(--height,58px);height:var(--height,58px);position:relative;display:flex;align-items:center;padding:5px 50px 5px 17px;transform:translateX(var(--shift,0px));border-radius:4px 1px 2px 4px;background:var(--c);color:var(--tc);border-bottom:4px solid #0004;border-top:3px solid #fff5;box-shadow:2px 3px 3px #302e252d;text-align:left}
.volume:before{content:"";position:absolute;top:2px;bottom:2px;right:0;width:34px;background:repeating-linear-gradient(to bottom,#e9dec4 0px,#e9dec4 2px,#c6baa4 3px,#f6edda 4px);border-left:3px solid #332c243f;border-right:4px solid #fff6;border-radius:0 1px 1px 0}
.volume:after{content:"";position:absolute;left:5px;top:2px;bottom:2px;width:4px;background:currentColor;opacity:.2}
.volume-title{font:700 var(--fs,29px)/1.12 "Noto Sans CJK SC","Source Han Sans SC",sans-serif;overflow-wrap:anywhere;white-space:normal;min-width:0;display:block}
#p1 .metrics,.page[id^="p1-extra-"] .metrics{margin-top:12px;padding-top:16px;margin-bottom:30px}.metrics .metric strong{font-size:49px}
#p5{background:#263b45;color:#fff9ed}.paper-stack{position:relative;background:#fff9ed;color:#222725;margin:0 18px 27px 15px;display:flex;flex-direction:column;justify-content:flex-start;padding:26px 38px 23px;isolation:isolate;box-shadow:1px 3px 3px #0004;border:1px solid #cfc2a6}
.paper-stack:before{content:"";position:absolute;z-index:-2;left:8px;right:-10px;top:10px;bottom:-20px;background:repeating-linear-gradient(to bottom,#ece3d0 0,#ece3d0 3px,#d3c7ae 4px,#fff5e3 5px);border:1px solid #b7a98f;transform:rotate(0.6deg);box-shadow:6px 10px 5px #0005}
.paper-stack:after{content:"";position:absolute;z-index:-1;inset:0;background:#fff9ed;box-shadow:inset 0 -1px #aaa087}
.paper-stack .paperhead{display:flex;align-items:center;justify-content:space-between;gap:18px;margin-bottom:16px;padding-bottom:12px;border-bottom:2px solid #b7ab95}
.paper-stack .label{font-size:32px;font-weight:800;letter-spacing:0}
.paper-stack .paper-count{font:800 48px/1.1 "Noto Sans CJK SC",sans-serif;white-space:nowrap;color:#8e3b31}
.paper-stack .bodycopy{font-size:42px;line-height:1.44}
.paper-stack .source{font-size:25px;margin:14px 0 0}
.paper-stack.thought{margin-left:48px;margin-right:7px;transform:rotate(-0.45deg);background:#eee3c9;flex:1;min-height:0}
.paper-stack.thought:after{background:#e8d5ac}.paper-stack.thought .bodycopy{font-size:46px;font-weight:700;line-height:1.5}
.paper-stack.thought .paper-count{color:#233c4f}.paper-stack.thought:before{transform:rotate(1.1deg);bottom:-25px}
#p5 .head{margin-bottom:22px}
#p10 .cipher-stack{margin-bottom:3px}#p10 .cipher-phrase{min-height:0;padding:12px 0;margin-bottom:38px}
#p10 .reveal-label{font:500 29px/1.3 "Noto Sans CJK SC",sans-serif;color:#e6e4d8;text-align:center;margin:0}
#p10 .cipher-letter{background:var(--acid);font-size:84px;padding:6px 12px;transform:none;clip-path:none}
#p10 .cipher-phrase.long .cipher-letter{font-size:62px;padding:6px 9px}
#p10 .cipher-spine .take{width:90px;text-align:center;background:var(--acid);padding:3px 0;border-left:0}

 .front-shelves{flex:1;min-height:0;display:flex;flex-direction:column;gap:12px;margin:0 0 12px}.front-shelf{flex:1;min-height:0;display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));gap:14px;padding:6px 12px 0;border-bottom:12px solid #b89b72;box-shadow:0 5px 0 #92734f}.front-shelf .cover{height:100%;align-items:flex-end;overflow:visible}.front-shelf .cover img{object-position:center bottom;filter:drop-shadow(3px 2px 1px #493d3633)}.front-shelf .spine{height:95%}

/* v2.5 adaptive composition */
#p2 .mini-covers{height:260px}#p2 .longest-cover{height:315px}
#p3 .exhibit{flex:1;min-height:0}#p3 .exhibit article{justify-content:space-evenly}#p3 .exhibit-covers{flex:1;min-height:0}#p3 .theme-copy{margin-bottom:20px}
#p4 .indexcovers{height:auto;flex:1;min-height:140px}#p4 .indexgroup .smallcopy{flex:0;margin-bottom:0}
#p5 .paper-stack{flex:1;justify-content:center}#p5 .paper-stack:before{bottom:-30px;box-shadow:5px 8px 0 #b9aa8e,9px 15px 0 #e3d6ba,12px 21px 5px #0005}
#p6 .pairs{flex:1;align-content:space-evenly;grid-template-rows:minmax(0,1fr) auto;gap:22px 72px}#p6 .pair .cover{height:460px;max-height:55%}#p6 .bridge{position:static;transform:none;grid-column:1/-1;justify-self:center;align-self:center;margin:0 0 16px;max-width:85%}
#p7 .fun-stage{justify-content:space-evenly}#p7 .fun-note .bodycopy{font-size:58px}#p7 .fun-source .bodycopy{font-size:48px}
#p8 .shelves{gap:30px 24px}#p8 .shelf-book .bookcaption{min-height:55px}
#p9 .calendar{flex:1;min-height:0;margin-bottom:30px;justify-content:space-evenly;text-align:center;padding:42px 55px}#p9 .day{font-size:300px}#p9 .dedication-quote{color:var(--ink);font-size:55px;margin:22px 0 10px;border-top:2px solid #c8b99b;padding-top:30px;width:100%}#p9 .dedication-source{color:var(--red);margin:0;font-size:30px}

/* v4.1: stable nine-gallery editorial layout, original type and colour system. */
:root{--paper:#F4EDDE;--white:#fff9ed;--ink:#171717}
.head h1,.coverhead h1,.p9-title{font-family:"Noto Serif CJK SC","Source Han Serif SC","Songti SC",serif;font-weight:800}
.coverhead .year,.coverhead .total strong{font-family:"Noto Sans CJK SC",sans-serif}
.coverhead.no-count{grid-template-columns:1fr}
.coverhead h1{font-size:84px;white-space:normal;line-height:1.15}.cover-en{font:700 25px/1.25 "Noto Sans CJK SC",sans-serif;color:var(--acid);margin:10px 0 0}.coverhead .alias{word-break:break-word}.duo:has(> :only-child){grid-template-columns:1fr}.duo:has(> :only-child) .author-side{border:0;padding-right:0}
.metrics{grid-template-columns:repeat(var(--metric-n,3),minmax(0,1fr))}
.metric strong{white-space:normal;overflow-wrap:anywhere}
.partial-note{font:26px/1.35 "Noto Sans CJK SC",sans-serif;margin:0 0 14px}
.front-shelf{border-bottom:15px solid #a7855c;box-shadow:0 6px 0 #765939,0 10px 8px #583b242b}
#p4{background:#edf0e3;color:var(--blue)}
.index-rail{position:relative;min-height:0;flex:1;margin:0 0 35px;display:grid;grid-template-rows:repeat(var(--n),minmax(0,1fr));gap:18px}
.index-rail:before{content:"";position:absolute;left:48px;top:24px;bottom:28px;border-left:3px solid #637687}
.index-entry{position:relative;min-height:0;display:grid;grid-template-columns:96px minmax(0,1fr) minmax(220px,40%);gap:24px;align-items:center;border-bottom:2px solid #829485;padding-bottom:13px}
.index-marker{z-index:1;justify-self:center;width:70px;height:70px;background:var(--blue);color:var(--white);border-radius:50%;display:grid;place-items:center;font:700 30px "Noto Sans CJK SC",sans-serif}
.index-entry:nth-child(even) .index-marker{background:var(--red)}
.index-text{min-width:0}.index-text h3{font-size:43px;line-height:1.2;margin:0 0 12px;overflow-wrap:anywhere}.index-text .smallcopy{font-size:34px;line-height:1.45}
.index-books{display:grid;grid-template-columns:repeat(var(--n),1fr);height:100%;min-height:0;gap:10px;padding:4px 0}
.index-books .cover{height:100%;min-height:0}
#p5{background:var(--red)}#p5 .head{margin-bottom:34px}
#p5 .paper-stack{margin-bottom:50px;box-shadow:2px 4px 1px #0005}
#p5 .paper-stack:before{bottom:-33px;background:repeating-linear-gradient(to bottom,#f7eddc 0,#f7eddc 3px,#a8987d 4px,#f3e7d2 5px);box-shadow:5px 8px 0 #b9aa8e,10px 16px 0 #e3d6ba,14px 23px 5px #0005}
#p5 .paper-stack.thought{transform:rotate(-.35deg)}
#p5 .paper-stack.thought .bodycopy{font-size:47px}
#p7 .fun-stage{justify-content:space-evenly}
#p8 .shelf-book .bookcaption{overflow-wrap:anywhere;font-size:30px;line-height:1.25;min-height:78px}
#p8 .shelf-book .ribbon{top:-2px;height:105px;box-shadow:3px 3px 0 #0002;clip-path:polygon(0 0,100% 0,100% 100%,50% 84%,0 100%)}
#p9 .calendar{box-shadow:14px 14px 0 #71382f,8px 23px 0 #b9a17d}
#p9 .dedication-source{color:var(--blue)}


/* v4.4: fixed curator epigraphs; single-pass compact paper layout. */
.head .curator-epigraph{display:flex;align-items:baseline;gap:8px 18px;flex-wrap:wrap;margin:8px 0 0;line-height:1.28}
.head .curator-epigraph .epigraph{font-size:30px;line-height:1.35;margin:0;max-width:100%;font-weight:500}
.epigraph-credit{font-size:22px;font-family:"Noto Sans CJK SC","Microsoft YaHei",sans-serif;line-height:1.32;opacity:.86;overflow-wrap:anywhere}
#p5 .head{margin-bottom:24px;padding-bottom:18px;flex-shrink:0}
#p5 .paper-stack{flex:1 1 0;min-height:0;margin:0 22px 44px 12px;padding:22px 36px 20px;justify-content:flex-start;transform:none}
#p5 .paper-stack:before{bottom:-16px;transform:none;box-shadow:4px 6px 0 #b9aa8e,7px 12px 0 #e3d6ba,9px 16px 3px #0005}
#p5 .paper-stack.thought{margin-left:32px;margin-right:12px;transform:none}
#p5 .paper-stack .paperhead{margin-bottom:12px;padding-bottom:8px;flex-shrink:0}
#p5 .paper-stack .label{font-size:30px}
#p5 .paper-stack .bodycopy{font-size:36px;line-height:1.38;overflow-wrap:anywhere;margin:0}
#p5 .paper-stack.thought .bodycopy{font-size:38px;line-height:1.38}
#p5 .paper-stack .source{font-size:23px;line-height:1.27;margin:12px 0 0;overflow-wrap:anywhere}
#p5 .paper-stack:last-of-type{margin-bottom:30px}

</style>
</head>
<body><main id="pages"></main>
<script type="application/json" id="exhibition-data">null</script>
<script>
const DATA=JSON.parse(document.getElementById("exhibition-data").textContent);
if(!DATA||DATA.demo!==false||!Number.isInteger(DATA.year)||!Array.isArray(DATA.completed))throw new Error("未注入已核实正式数据，停止渲染");
document.documentElement.dataset.exhibitionMode="production";
const $=(tag,cls="",s="")=>{const e=document.createElement(tag);if(cls)e.className=cls;if(s!==""&&s!=null)e.textContent=s;return e};
const add=(p,tag,cls,s)=>{const e=$(tag,cls,s);p.append(e);return e};
const book=(b)=>{const x=$("figure","cover");const fallback=()=>{x.replaceChildren();const sp=add(x,"div","spine");sp.style.setProperty("--c","#d9d1bd");add(sp,"span","",b?.title||"");};if(b?.cover){const im=$("img");im.alt=b.title||"";im.addEventListener("error",fallback,{once:true});im.src=b.cover;x.append(im)}else fallback();return x};
const footer=(p,n)=>{const f=add(p,"footer");add(f,"span","","策展创意与设计 © @qazwsx");add(f,"span","",String(n).padStart(2,"0")+" / 09")};
const pages=document.getElementById("pages");

function page(n,c=""){const p=add(pages,"section","page "+c);p.id="p"+n;footer(p,n);return p}
const EPIGRAPHS={
 p2:["我自己就是我这本书的主题。","蒙田《随笔集·致读者》｜节译"],
 p3:["我偏爱许多此处未提及的事物。","辛波斯卡《种种可能》｜节译"],
 p4:["无穷的远方，无数的人们，都和我有关。","鲁迅《这也是生活》"],
 p5:["记忆是一种选择。","王鸥行《大地上我们转瞬即逝的绚烂》｜节译"],
 p6:["没有人是一座孤岛。","约翰·多恩《紧急时刻的默想》第十七篇｜节译"],
 p7:["越来越奇怪了！","刘易斯·卡罗尔《爱丽丝梦游仙境》｜节译"],
 p8:["对心中一切未解之事，要有耐心。","里尔克《给青年诗人的信》第四封｜节译"]
};
function head(p,title,d,cls=""){const h=add(p,"header","head "+cls);add(h,"h1","",title);const q=EPIGRAPHS[p.id];if(q){const line=add(h,"div","curator-epigraph");add(line,"span","epigraph",q[0]);add(line,"span","epigraph-credit","—— "+q[1])}return h}
function p1(){
 const all=(DATA.completed||[]).filter(b=>b&&typeof b.title==="string"&&b.title.trim());
 const chunks=[];for(let i=0;i<all.length;i+=25)chunks.push(all.slice(i,i+25));if(!chunks.length)chunks.push([]);
 chunks.forEach((list,k)=>{
  const p=page(1);if(k)p.id="p1-extra-"+k;const h=add(p,"div","coverhead");const l=add(h,"div");if(DATA.name)add(l,"p","alias",DATA.name+" 的");add(l,"div","year",String(DATA.year));add(l,"h1","","个人书展"+(k?" · 续":""));add(l,"p","cover-en","ANNUAL BOOK EXHIBITION");const tot=add(h,"div","total");
  if(Number.isFinite(DATA.completedCount)||(all.length&&DATA.completedComplete!==false)){add(tot,"strong","",String(Number.isFinite(DATA.completedCount)?DATA.completedCount:all.length));add(tot,"span","","本年度完读")}else{tot.remove();h.classList.add("no-count")}
  if(DATA.completedComplete===false&&!k)add(p,"p","partial-note","以下为已核实的部分完读书目");const stage=add(p,"div","front-shelves");const cols=list.length<=4?Math.max(1,list.length):list.length<=9?3:list.length<=16?4:5;
  for(let i=0;i<list.length;i+=cols){const row=add(stage,"div","front-shelf");row.style.setProperty("--n",cols);list.slice(i,i+cols).forEach(b=>row.append(book(b)));}
  if(!k&&DATA.metrics?.length){const m=add(p,"div","metrics");m.style.setProperty("--metric-n",Math.min(DATA.metrics.length,tot.isConnected?3:4));(DATA.metrics||[]).slice(0,tot.isConnected?3:4).forEach(q=>{const x=add(m,"div","metric");add(x,"strong","",q.value);add(x,"span","",q.label)})}
 });
}
function p2(){const d=DATA.p2;if(!d)return;const p=page(2,"dark");head(p,"读书时的你",d);const dd=add(p,"div","duo");if(d.author){const a=add(dd,"div","author-side");add(a,"div","label","年度作者");add(a,"div","author-name",d.author);if(d.authorMetric)add(a,"div","author-metric",d.authorMetric);const mm=add(a,"div","mini-covers");mm.style.setProperty("--n",Math.min((d.authorBooks||[]).length||1,4));(d.authorBooks||[]).slice(0,4).forEach(b=>mm.append(book(b)))}if(d.longest){const a=add(dd,"div","longest-side");add(a,"div","label","停留最久的一本");const c=add(a,"div","longest-cover");c.append(book(d.longest));c.firstChild.style.height="100%";add(a,"div","longest-time",d.longest.time);add(a,"p","bookcaption",d.longest.title)}if(d.observation||d.note){const c=add(p,"div","reader-sheet");if(d.observation)add(c,"p","bodycopy",d.observation);if(d.note){add(c,"blockquote","",d.note);if(d.noteSource)add(c,"p","source",d.noteSource)}}}
function p3(){const d=DATA.p3;if(!d)return;const p=page(3);head(p,"年度阅读偏爱",d);if(d.theme)add(p,"h2","theme-big",d.theme);const e=add(p,"div","exhibit");const g=(d.groups||[]).slice(0,3);e.style.setProperty("--n",g.length||1);g.forEach(q=>{const a=add(e,"article");add(a,"h3","",q.label);const bc=add(a,"div","exhibit-covers");(q.books||[q.book].filter(Boolean)).slice(0,2).forEach(b=>bc.append(book(b)));add(a,"p","bookcaption",q.caption||q.book?.title||"")});if(d.observation)add(p,"p","theme-copy",d.observation)}
function p4(){const d=DATA.p4;if(!d?.groups?.length)return;const p=page(4);head(p,"年度精神索引",d);const g=add(p,"div","index-rail");const rows=d.groups.slice(0,4);g.style.setProperty("--n",rows.length);rows.forEach((q,i)=>{const x=add(g,"article","index-entry");const m=add(x,"div","index-marker");add(m,"span","",String(i+1).padStart(2,"0"));const t=add(x,"div","index-text");add(t,"h3","",q.label);if(q.copy)add(t,"p","smallcopy",q.copy);const c=add(x,"div","index-books");c.style.setProperty("--n",Math.max(1,Math.min((q.books||[]).length,2)));(q.books||[]).slice(0,2).forEach(b=>c.append(book(b)))})}
function p5(){
 const d=DATA.p5;if(!d||(!d.quote&&!d.note))return;
 const short=(value,n)=>{const t=String(value||"").trim(),chars=Array.from(t);if(chars.length<=n)return {text:t,excerpt:false}; const part=chars.slice(0,n).join("");const cut=Math.max(part.lastIndexOf("。"),part.lastIndexOf("！"),part.lastIndexOf("？"),part.lastIndexOf("；"));return cut>=15?{text:part.slice(0,cut+1),excerpt:true}:{text:"",excerpt:false}};
 const q=short(d.quote,85),n=short(d.note,85);if(!q.text&&!n.text)return;
 const p=page(5,"dark");head(p,"抄在手边的句子",d);
 const pile=(kind,label,count,content,source)=>{const x=add(p,"article","paper-stack "+kind);const h=add(x,"div","paperhead");add(h,"span","label",label);if(Number.isFinite(count)&&count>=1)add(h,"strong","paper-count",String(count)+" 条");add(x,"p","bodycopy",content);if(source)add(x,"p","source",source);return x};
 if(q.text)pile("highlight",d.quoteExcerpt||q.excerpt?"划过的文字 · 节选":"划过的文字",d.highlightCount,q.text,d.quoteSource);
 if(n.text)pile("thought",d.noteExcerpt||n.excerpt?"写下的想法 · 节选":"写下的想法",d.thoughtCount,n.text,d.noteSource);
}
function p6(){const d=DATA.p6;if(!d)return;const p=page(6);head(p,"书与书之间",d,"bridgehead");const x=add(p,"div","pairs");(d.books||[]).slice(0,2).forEach(b=>{const a=add(x,"article","pair");a.append(book(b));add(a,"h3","",b.title);add(a,"p","source",b.author);if(b.detail)add(a,"p","smallcopy",b.detail)});if(d.connection)add(x,"div","bridge",d.connection);if(d.observation)add(p,"p","bridge-copy",d.observation)}
function p7(){const d=DATA.p7;if(!d)return;const p=page(7);head(p,"读书时的意外发现",d);const s=add(p,"div","fun-stage");if(d.quote){const x=add(s,"article","fun-source");add(x,"div","label",d.quoteExcerpt?"书中原文 · 节选":"书中原文");add(x,"p","bodycopy",d.quote);add(x,"p","source",d.quoteSource)}if(d.note){const x=add(s,"article","fun-note");add(x,"div","label",d.noteExcerpt?"你的批注 · 节选":"你的批注");add(x,"p","bodycopy",d.note)}if(d.observation)add(s,"p","fun-observation",d.observation)}
function p8(){const d=DATA.p8;if(!d?.books?.length)return;const p=page(8);head(p,"未完待续…");const g=add(p,"div","shelves");const n=Math.min(d.books.length,6);g.style.setProperty("--cols",n===4?2:n<=2?n:3);g.style.setProperty("--rows",n<=3?1:2);d.books.slice(0,6).forEach(b=>{const x=add(g,"article","shelf-book");add(x,"div","ribbon");x.append(book(b));add(x,"p","bookcaption",b.title)});if(d.observation)add(p,"p","unfinished-copy",d.observation)}
function p9(){const d=DATA.p9;if(!d?.quote)return;const p=page(9,"dark");add(p,"h1","p9-title","送给你的祝福");const dt=new Date(d.date+"T12:00:00+08:00");const fmt=(a)=>new Intl.DateTimeFormat("zh-CN",{...a,timeZone:"Asia/Shanghai"}).format(dt);const c=add(p,"div","calendar");const top=add(c,"div","date-top");add(top,"span","",d.date.slice(0,4));add(top,"span","",fmt({month:"long"}));add(c,"div","day",String(+d.date.slice(8,10)));add(c,"div","weekday",fmt({weekday:"long"}));add(c,"p","dedication-quote",d.quote);add(c,"p","dedication-source",d.source)}

[p1,p2,p3,p4,p5,p6,p7,p8,p9].forEach(fn=>fn());
const renderedPages=Array.from(document.querySelectorAll(".page"));
renderedPages.forEach((p,i)=>{const f=p.querySelector("footer");if(f&&f.lastElementChild)f.lastElementChild.textContent=String(i+1).padStart(2,"0")+" / "+String(renderedPages.length).padStart(2,"0")});
/* Optional programmatic overflow diagnostics, after real browser text layout.
   Record warnings once; never rebuild or rerender automatically. */
window.exhibitionLayoutCheck=()=>Array.from(document.querySelectorAll(".page")).flatMap(p=>{const r=p.getBoundingClientRect(),issues=[];for(const e of p.querySelectorAll("h1,h2,h3,p,blockquote,.source,.label,.bookcaption,.volume-title")){const b=e.getBoundingClientRect();if(e.scrollWidth>e.clientWidth+2||b.right>r.right-12||b.bottom>r.bottom-70||b.left<r.left+12)issues.push({page:p.id,text:e.textContent.slice(0,70)})}if(p.scrollHeight>p.clientHeight+1)issues.push({page:p.id,reason:"page overflow"});return issues});

const qs=new URLSearchParams(location.search);if(qs.has("atlas"))document.body.classList.add("atlas");if(qs.has("page")){document.body.classList.add("single");const target=qs.get("page");document.querySelectorAll(".page").forEach(x=>{if(x.id!=="p"+target)x.remove()})}
</script>
</body></html>
```
<!-- FIXED_HTML_END -->

## 附录 C｜一次批量渲染程序

```python
# AI executor only. Run with platform-provided Playwright/browser; never ask reader
# to run it. The script takes an already verified data dict. It does not use API keys.
from pathlib import Path
import json, re, time
from playwright.sync_api import sync_playwright

def render(md_path, data, out_dir, browser_executable=None):
    if data.get("demo") is not False or not isinstance(data.get("completed"),list):
        raise ValueError("没有正式展览数据")
    md=Path(md_path).read_text(encoding="utf-8")
    # Extract the exact embedded template; do not regenerate its CSS/JavaScript.
    block=re.search(r"(?ms)^<!-- FIXED_HTML_BEGIN -->\s*\n```html\n(.*?)\n```\s*\n<!-- FIXED_HTML_END -->$",md)
    if not block: raise ValueError("未提取到内置模板")
    out=Path(out_dir).resolve(); out.mkdir(parents=True,exist_ok=True)
    marker='<script type="application/json" id="exhibition-data">null</script>'
    if block[1].count(marker)!=1: raise ValueError("模板注入标记错误")
    # JSON-only insertion: all text is rendered with textContent.
    encoded=json.dumps(data,ensure_ascii=False,allow_nan=False).replace("<","\\u003c")
    html=out/"exhibition.html"
    html.write_text(block[1].replace(marker,marker.replace(">null<",">"+encoded+"<")),encoding="utf-8")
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
```

**现在执行，不总结。** 未取得署名第一轮只说开头固定两句；已完成署名进入授权，合法授权后直接取数与生成。若用户明确要求审阅修改，则响应其请求。

<!-- END_OF_START_V45 -->
