#!/usr/bin/env python3
"""
search_hci.py — 检索 HCI 顶刊/顶会最接近的论文（服务 hci-topic-interrogation skill 拷打四步第 2 步）。

来源：OpenAlex（主，结构化元数据 + 引用数 + 摘要 + OA）+ DBLP（venue 权威校准）。
只负责「找到 + 结构化」，不判断 novelty。novelty 判断交给拷打四步第 3/4 步。

用法：
  python search_hci.py "topic keywords here" [--per-page N] [--include-non-hci] [--out FILE.md] [--json]

依赖：Python 3.8+，仅标准库（urllib / json / argparse / datetime / os）。
"""
import argparse
import json
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timezone

# OpenAlex polite pool 建议填自己的邮箱；可用环境变量 OPENALEX_MAILTO 覆盖。
MAILTO = os.environ.get("OPENALEX_MAILTO", "your-email@example.com")

# (canonical, [substring aliases])。匹配是启发式的，最终以 DBLP / 人工核对为准。
HCI_VENUES = [
    ("CHI", ["human factors in computing systems", "sigchi"]),
    ("UIST", ["user interface software and technology"]),
    ("CSCW", ["computer-supported cooperative work", "computer supported cooperative work"]),
    ("IMWUT/UbiComp", ["interactive, mobile, wearable", "ubicomp", "ubiquitous and pervasive computing"]),
    ("DIS", ["designing interactive systems"]),
    ("CHI PLAY", ["chi play", "computer-human interaction in play"]),
    ("MobileHCI", ["mobile hci", "human-computer interaction with mobile devices"]),
    ("ASSETS", ["computers and accessibility"]),
    ("IUI", ["intelligent user interfaces"]),
    ("GROUP", ["supporting group work"]),
    ("EICS", ["engineering interactive computing systems"]),
    ("TOCHI", ["transactions on computer-human interaction"]),
    ("IJHCS", ["international journal of human-computer studies"]),
    ("IJHCI", ["international journal of human-computer interaction"]),
    ("Interacting with Computers", ["interacting with computers"]),
    ("PACM HCI", ["proceedings of the acm on human-computer interaction"]),
]


def http_get_json(url):
    req = urllib.request.Request(
        url, headers={"User-Agent": f"hci-topic-interrogation/1.0 (mailto:{MAILTO})"}
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def reconstruct_abstract(inv):
    """OpenAlex 的 abstract_inverted_index 是 {word: [positions]}，还原成文本。"""
    if not inv:
        return ""
    positions = []
    for word, idxs in inv.items():
        for i in idxs:
            positions.append((i, word))
    positions.sort()
    return " ".join(w for _, w in positions)


def match_venue(work):
    """返回 (venue_label 或 None, 来源显示名)。"""
    src = (work.get("primary_location") or {}).get("source") or {}
    names = []
    if src.get("display_name"):
        names.append(src["display_name"].lower())
    hv = work.get("host_venue") or {}
    if hv.get("display_name"):
        names.append(hv["display_name"].lower())
    joined = " | ".join(names)
    srcname = src.get("display_name") or hv.get("display_name") or ""
    for label, aliases in HCI_VENUES:
        for a in aliases:
            if a in joined:
                return label, srcname
    return None, srcname


def search_openalex(query, per_page, include_non_hci):
    params = {
        "search": query,
        "per-page": str(per_page),
        "mailto": MAILTO,
        "select": "display_name,publication_year,publication_date,cited_by_count,doi,"
                  "primary_location,host_venue,open_access,authorships,abstract_inverted_index,type",
    }
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
    data = http_get_json(url)
    rows = []
    for w in data.get("results", []):
        venue, srcname = match_venue(w)
        if not include_non_hci and venue is None:
            continue
        authors = [
            a.get("author", {}).get("display_name", "")
            for a in w.get("authorships", [])
            if a.get("author")
        ]
        oa = (w.get("open_access") or {}).get("oa_url")
        rows.append({
            "title": w.get("display_name"),
            "venue": venue or srcname or "?",
            "is_hci_venue": venue is not None,
            "year": w.get("publication_year"),
            "citations": w.get("cited_by_count"),
            "doi": w.get("doi"),
            "oa_url": oa,
            "type": w.get("type"),
            "authors": authors[:5],
            "abstract": reconstruct_abstract(w.get("abstract_inverted_index")),
        })
    rows.sort(key=lambda r: (not r["is_hci_venue"], -(r["citations"] or 0)))
    return data.get("meta", {}).get("count", 0), rows


def search_dblp(query):
    url = "https://dblp.org/search/publ/api?" + urllib.parse.urlencode(
        {"q": query, "format": "json", "h": "30"}
    )
    try:
        data = http_get_json(url)
    except Exception as e:  # DBLP 失败不阻断主流程
        return [{"error": f"DBLP query failed: {e}"}]
    hits = data.get("result", {}).get("hits", {}).get("hit", [])
    out = []
    for h in hits:
        info = h.get("info", {})
        out.append({
            "title": info.get("title"),
            "venue": info.get("venue"),
            "year": info.get("year"),
            "doi": info.get("doi"),
            "authors": info.get("authors", {}).get("author", []),
        })
    return out


def render_md(query, per_page, include_non_hci, count, oa_rows, dblp_rows):
    now = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
    lines = [
        "# 检索结果（拷打四步第 2 步）",
        "",
        "## 证据边界",
        f"- 检索时间：{now}",
        f"- 查询词：{query}",
        f"- 库：OpenAlex（主）+ DBLP（venue 校准）",
        f"- per-page：{per_page}；包含非 HCI venue：{'是' if include_non_hci else '否'}",
        f"- OpenAlex 命中总数：{count}",
        "",
        "## OpenAlex 结构化结果（HCI venue 优先 + 引用数降序）",
        "",
    ]
    if not oa_rows:
        lines.append("（无结果，或全部被 venue 过滤；可加 --include-non-hci 看相邻工作）")
    for i, r in enumerate(oa_rows, 1):
        tag = "🎯 HCI" if r["is_hci_venue"] else "· 相邻"
        lines.append(f"### {i}. {r['title']}  {tag}")
        lines.append(f"- venue: {r['venue']} | year: {r['year']} | 引用: {r['citations']} | type: {r['type']}")
        if r["authors"]:
            lines.append(f"- authors: {', '.join(r['authors'])}")
        if r["doi"]:
            lines.append(f"- doi: {r['doi']}")
        if r["oa_url"]:
            lines.append(f"- OA: {r['oa_url']}")
        if r["abstract"]:
            lines.append(f"- abstract: {r['abstract'][:500]}")
        lines.append("")
    lines += ["## DBLP（venue 权威校准）", ""]
    if not dblp_rows:
        lines.append("（无）")
    for h in dblp_rows:
        if "error" in h:
            lines.append(f"- {h['error']}")
            continue
        auth = ", ".join(h["authors"][:5]) if isinstance(h["authors"], list) else str(h["authors"])
        lines.append(f"- {h['title']} | {h['venue']} | {h['year']} | {h['doi']} | {auth}")
    lines += [
        "",
        "> 注意：检索只负责「找到 + 结构化」，novelty 判断交给拷打四步第 3/4 步（references/novelty-argument.md）。",
    ]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description="检索 HCI 顶刊/顶会论文")
    ap.add_argument("query", help="选题关键词/查询词")
    ap.add_argument("--per-page", type=int, default=25, help="OpenAlex 每页条数，默认 25")
    ap.add_argument("--include-non-hci", action="store_true", help="同时显示非 HCI venue 的相邻工作")
    ap.add_argument("--out", help="输出 Markdown 文件路径（不填则打印到 stdout）")
    ap.add_argument("--json", action="store_true", help="输出 JSON 而非 Markdown")
    args = ap.parse_args()

    try:
        count, oa_rows = search_openalex(args.query, args.per_page, args.include_non_hci)
        dblp_rows = search_dblp(args.query)
    except Exception as e:
        print(f"error: {e}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(
            {"evidence": {"query": args.query, "per_page": args.per_page, "openalex_count": count},
             "openalex": oa_rows, "dblp": dblp_rows},
            ensure_ascii=False, indent=2))
    else:
        md = render_md(args.query, args.per_page, args.include_non_hci, count, oa_rows, dblp_rows)
        if args.out:
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(md)
            print(f"written to {args.out}")
        else:
            print(md)


if __name__ == "__main__":
    main()
