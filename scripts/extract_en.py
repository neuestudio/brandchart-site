"""창간호 영문 문구 → data/charts-en.json (퍼블리싱 키트 layout/EN.json 기준, 현재 EN PDF와 대조)
실행: <venv>/bin/python -I scripts/extract_en.py "<브랜드차트 사이트 폴더>" "<EN PDF>"
"""
import json, re, sys
from pathlib import Path
import fitz
KIT = Path(sys.argv[1]) / "BrandChart_Publishing_Kit" / "automation"
ROOT = Path(__file__).resolve().parent.parent
ko = json.load(open(ROOT / "data" / "charts.json"))
index = {c["chart_id"]: c["roles"]["EN"] for c in json.load(open(KIT / "content_index.json"))["charts"]}
layout = json.load(open(KIT / "layout" / "EN.json"))
spans = {s["id"]: s["text"] for p in layout["pages"] for s in p["spans"]}
links = json.load(open(KIT / "source_links.json"))["editions"]["EN"]
questions = {}
for level, text, page in layout["toc"]:
    m = re.match(r"(\d\d) (.+)", text)
    if level == 2 and m: questions[m.group(1)] = m.group(2)
AX = {"brand": "Companies & Brands", "place": "Cities & Places", "culture": "K-Culture"}
pdf = fitz.open(sys.argv[2])
# 11.09판 PDF에서 바뀐 문구 (키트 layout은 11.02판)
FIX = {("14", "scope"): "14 · 31 cities/counties in Gyeonggi · Employment: H2 2024; medical spending: full-year 2024 · Net flows in people and won",
       ("17", "scope"): "17 · All 5 series in the Q1 2025 slate · First 6 weeks from release · Netflix TV Top 10, 93 countries and territories",
       ("19", "title"): "Foreign-film admissions in Korea rose 21% overall and about 5% excluding the ten top-grossing films"}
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
    page_text = norm(pdf[c["page"] - 1].get_text())
    for k in ("title", "support", "scope", "footnote"):
        if norm(e[k]) not in page_text:
            print("MISMATCH", c["id"], k, "|", e[k][:90])
    out.append(e)
json.dump(out, open(ROOT / "data" / "charts-en.json", "w"), ensure_ascii=False, indent=1)
print("charts-en", len(out))
