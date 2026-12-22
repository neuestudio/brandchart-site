"""창간호 중문 문구 → data/charts-zh.json (퍼블리싱 키트 layout/ZH.json 기준, 현재 ZH PDF와 대조)
실행: <venv>/bin/python -I scripts/extract_zh.py "<브랜드차트 사이트 폴더>" "<ZH PDF>"
"""
import json, re, sys
from pathlib import Path
import fitz
KIT = Path(sys.argv[1]) / "BrandChart_Publishing_Kit" / "automation"
ROOT = Path(__file__).resolve().parent.parent
ko = json.load(open(ROOT / "data" / "charts.json"))
index = {c["chart_id"]: c["roles"]["ZH"] for c in json.load(open(KIT / "content_index.json"))["charts"]}
layout = json.load(open(KIT / "layout" / "ZH.json"))
spans = {s["id"]: s["text"] for p in layout["pages"] for s in p["spans"]}
links = json.load(open(KIT / "source_links.json"))["editions"]["ZH"]
questions = {}
for level, text, page in layout["toc"]:
    m = re.match(r"(\d\d)\s*(.+)", text)
    if level == 2 and m: questions[m.group(1)] = m.group(2)
AX = {"brand": "企业与品牌", "place": "城市与场所", "culture": "韩国文化"}
pdf = fitz.open(sys.argv[2])
for level, text, page in pdf.get_toc():                     # 질문도 11.09판 PDF 북마크 기준
    m = re.match(r"(\d\d)\s*(.+)", text)
    if level == 2 and m: questions[m.group(1)] = m.group(2)
# 11.09판 PDF에서 바뀐 문구 (키트 layout은 11.02판)
FIX = {}
CJK = r"[\u3000-\u303f\u3400-\u9fff\uff00-\uffef《》“”‘’（），、：；。！？]"
def zh_space(t):                                    # 한자·전각부호 옆 공백 제거 (영문 단어 사이 공백은 유지)
    t = re.sub(r"\s+(?=" + CJK + ")", "", t)
    return re.sub(r"(?<=" + CJK + r")\s+", "", t)
norm = lambda t: re.sub(r"[\s­]+", "", t)
out = []
for c in ko:
    r = index[c["id"]]
    join = lambda k: re.sub(r"\s+", " ", " ".join(spans[i] for i in r.get(k, []))).strip()
    e = {"id": c["id"], "axis": c["axis"], "axisLabel": AX[c["axis"]], "question": questions[c["id"]],
         "title": join("main_statement"), "support": join("supporting_explanation"), "scope": join("scope_line"),
         "footnote": join("footnote"), "sources": [{"label": l["label"], "url": l["url"]} for l in links if l["chart_id"] == c["id"]],
         "page": c["page"]}
    for (i, k), v in FIX.items():
        if i == c["id"]: e[k] = v
    e["limitations"] = [e["footnote"]] if e["footnote"] else []
    # 중문판은 쪽수가 국문판과 다르다 → 범위 줄("NN · ")이 있는 쪽을 찾는다
    hits = [n for n in range(pdf.page_count) if re.search(r"^" + c["id"] + r" · ", pdf[n].get_text(), re.M)]
    if len(hits) == 1: e["page"] = hits[0] + 1
    else: print("PAGE?", c["id"], hits)
    # 제목·설명·범위 줄은 11.09판 PDF 첫 세 줄에서 (키트 layout은 11.02판이고 글자 사이 공백이 섞여 있다)
    lines = [l.strip() for l in pdf[e["page"] - 1].get_text().split("\n") if l.strip()]
    if lines[2].startswith(c["id"] + " · "):
        e["title"], e["support"], e["scope"] = lines[0], lines[1], lines[2]
    else: print("LINES?", c["id"], lines[:3])
    e["footnote"] = zh_space(e["footnote"]); e["limitations"] = [e["footnote"]] if e["footnote"] else []
    page_text = norm(pdf[e["page"] - 1].get_text())
    for k in ("title", "support", "scope", "footnote"):
        if norm(e[k]) not in page_text:
            print("MISMATCH", c["id"], k, "|", e[k][:90])
    out.append(e)
json.dump(out, open(ROOT / "data" / "charts-zh.json", "w"), ensure_ascii=False, indent=1)
print("charts-zh", len(out))
