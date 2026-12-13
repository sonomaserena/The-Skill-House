#!/usr/bin/env python3
"""Structural DOCX inventory for model-assisted source-faithful conversion.

This intentionally is not a DOCX→Markdown converter and cannot establish
semantic completeness for every OOXML construct.
"""
from __future__ import annotations
import argparse
from collections import Counter
import json
from pathlib import Path
import sys
from zipfile import ZipFile
import xml.etree.ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
PR = "{http://schemas.openxmlformats.org/package/2006/relationships}"
NS = {"w": W[1:-1]}

def attr(e, key):
    return None if e is None else e.attrib.get(W+key)

def content_text(el):
    pieces = []
    for node in el.iter():
        if node.tag in (W+"t", W+"delText"):
            pieces.append(node.text or "")
        elif node.tag == W+"tab":
            pieces.append("\t")
        elif node.tag in (W+"br", W+"cr"):
            pieces.append("\n")
    return "".join(pieces)

def parse(z, member):
    return ET.fromstring(z.read(member)) if member in z.namelist() else None

def style_map(xml):
    styles = {}
    if xml is None:
        return styles
    for st in xml.findall(W+"style"):
        sid = attr(st, "styleId")
        name = st.find(W+"name")
        ppr = st.find(W+"pPr")
        num = ppr.find(W+"numPr") if ppr is not None else None
        ol = ppr.find(W+"outlineLvl") if ppr is not None else None
        based = st.find(W+"basedOn")
        styles[sid] = {
            "name": attr(name, "val"), "type": attr(st, "type"),
            "based_on": attr(based, "val"),
            "outline_level": attr(ol, "val"),
            "numbering": num_info(num),
        }
    return styles

def num_info(pr):
    if pr is None:
        return None
    ilvl = pr.find(W+"ilvl")
    nid = pr.find(W+"numId")
    return {"numId": attr(nid, "val"), "ilvl": attr(ilvl, "val")}

def numbering_map(xml):
    abstract = {}
    nums = {}
    if xml is None:
        return {"abstract": abstract, "num": nums}
    for a in xml.findall(W+"abstractNum"):
        aid = attr(a, "abstractNumId")
        levels = {}
        for lv in a.findall(W+"lvl"):
            level_id = attr(lv, "ilvl")
            settings = {}
            for tag in ("start","numFmt","lvlText","suff","lvlJc"):
                settings[tag] = attr(lv.find(W+tag), "val")
            levels[level_id] = settings
        abstract[aid] = levels
    for n in xml.findall(W+"num"):
        nid = attr(n, "numId")
        overrides = {}
        for ov in n.findall(W+"lvlOverride"):
            level = attr(ov, "ilvl")
            st = ov.find(W+"startOverride")
            nested = ov.find(W+"lvl")
            overrides[level] = {"start_override": attr(st,"val"),
                                "numFmt": attr(nested.find(W+"numFmt"),"val") if nested is not None else None,
                                "lvlText": attr(nested.find(W+"lvlText"),"val") if nested is not None else None}
        nums[nid] = {"abstractNumId": attr(n.find(W+"abstractNumId"), "val"), "overrides": overrides}
    return {"abstract": abstract, "num": nums}

def effective_style(style_id, styles):
    curr = style_id
    visited = set()
    outline = None
    num = None
    while curr and curr not in visited:
        visited.add(curr)
        st = styles.get(curr, {})
        if outline is None:
            outline = st.get("outline_level")
        if num is None:
            num = st.get("numbering")
        curr = st.get("based_on")
    return outline, num

def number_details(eff, numbering):
    if not eff or not eff.get("numId"):
        return None
    nid = eff["numId"]
    idx = str(eff.get("ilvl") or "0")
    group = numbering["num"].get(nid, {})
    aid = group.get("abstractNumId")
    lv = numbering["abstract"].get(aid, {}).get(idx, {}).copy()
    ov = group.get("overrides", {}).get(idx, {})
    if ov.get("start_override"):
        lv["start"] = ov["start_override"]
    for k in ("numFmt","lvlText"):
        if ov.get(k):
            lv[k] = ov[k]
    return {"numId": nid, "ilvl": idx, "abstractNumId": aid, **lv}

def relationships(z):
    relroot = parse(z, "word/_rels/document.xml.rels")
    rel = {}
    if relroot is not None:
        for elem in relroot:
            rel[elem.attrib.get("Id")] = {
                "target": elem.attrib.get("Target"),
                "type": elem.attrib.get("Type","").rsplit("/",1)[-1],
                "mode": elem.attrib.get("TargetMode"),
            }
    return rel

def inspect(path):
    with ZipFile(path) as z:
        names = set(z.namelist())
        document = parse(z, "word/document.xml")
        if document is None:
            raise ValueError("No word/document.xml")
        styles = style_map(parse(z, "word/styles.xml"))
        numbering = numbering_map(parse(z, "word/numbering.xml"))
        rels = relationships(z)
        body = document.find(W+"body")
        if body is None:
            raise ValueError("No word/body")
        records = []
        headings = Counter()
        numb = Counter()
        flags = Counter()
        def para(p, container):
            pr = p.find(W+"pPr")
            sty = pr.find(W+"pStyle") if pr is not None else None
            sid = attr(sty,"val")
            local_outline = pr.find(W+"outlineLvl") if pr is not None else None
            outline, inherited_num = effective_style(sid, styles)
            outline = attr(local_outline,"val") if local_outline is not None else outline
            num_local = pr.find(W+"numPr") if pr is not None else None
            num = num_info(num_local) if num_local is not None else inherited_num
            nd = number_details(num, numbering)
            links = []
            for link in p.iter(W+"hyperlink"):
                rid = link.get(R+"id")
                links.append({"text": content_text(link), "relationship_id":rid,
                              "target":rels.get(rid, {}).get("target") if rid else link.get(W+"anchor")})
            for tag, label in ((W+"ins","insertions"),(W+"del","deletions"),(W+"drawing","drawings"),
                               (W+"pict","pictures"),(W+"fldSimple","fields"),(W+"instrText","field_instr"),
                               (W+"footnoteReference","footnote_anchors"),(W+"endnoteReference","endnote_anchors"),
                               (W+"commentRangeStart","comments"),(W+"txbxContent","textboxes")):
                if any(True for _ in p.iter(tag)):
                    flags[label]+=1
            rec={"type":"paragraph", "container":container, "index": len(records), "text":content_text(p),
                 "style_id":sid, "effective_style_id":sid or ("Normal" if "Normal" in styles else None),
                 "style_name":styles.get(sid or "Normal",{}).get("name"),
                 "outline_level":outline, "numbering":nd, "hyperlinks":links,
                 "run_count":len(list(p.iter(W+"r")))}
            records.append(rec)
            if sid and "heading" in sid.lower():
                headings[sid]+=1
            if nd:
                numb[nd.get("numFmt") or "unknown"]+=1
        def table(t, container):
            trlist=t.findall(W+"tr")
            grid=[len(r.findall(W+"tc")) for r in trlist]
            records.append({"type":"table_start","index":len(records),"container":container,
                            "rows":len(trlist),"physical_cells_per_row":grid})
            for rowidx,tr in enumerate(trlist):
                for colidx,tc in enumerate(tr.findall(W+"tc")):
                    for child in tc:
                        if child.tag==W+"p":
                            para(child, f"{container}/table/r{rowidx+1}c{colidx+1}")
                        elif child.tag==W+"tbl":
                            table(child, f"{container}/nested_table")
            records.append({"type":"table_end","index":len(records),"container":container})
        for child in body:
            if child.tag==W+"p":
                para(child, "body")
            elif child.tag==W+"tbl":
                table(child, "body")
        parts = {"footnotes": "word/footnotes.xml", "endnotes": "word/endnotes.xml",
                 "comments": "word/comments.xml", "numbering": "word/numbering.xml",
                 "styles": "word/styles.xml"}
        summary = {
            "input":str(path), "total_records":len(records),
            "paragraph_count":sum(r["type"]=="paragraph" for r in records),
            "heading_style_counts":dict(headings), "list_format_counts":dict(numb),
            "flags":dict(flags),
            "parts_present":{k:v in names for k,v in parts.items()},
            "media_part_count":len([x for x in names if x.startswith("word/media/")]),
            "header_footer_parts":sorted(x for x in names if x.startswith(("word/header","word/footer")) and x.endswith(".xml")),
            "warnings":[
                "This is an inventory, not proof of complete extraction or conversion fidelity.",
                "Display numbering labels and some fields are generated; inspect source OOXML and rendering.",
                "Text boxes, nested objects, revision states, and complex table merges require additional review where present.",
            ],
        }
        substantive=[r for r in records if r["type"]=="paragraph" and r["text"].strip()]
        summary["first_substantive_text"]=substantive[0]["text"] if substantive else None
        summary["last_substantive_text"]=substantive[-1]["text"] if substantive else None
        return {"summary":summary,"blocks":records,"styles":styles,"numbering_definitions":numbering,
                "document_relationships":rels}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("input",type=Path)
    p.add_argument("--out",type=Path)
    args=p.parse_args()
    try:
        result=inspect(args.input.resolve())
    except Exception as e:
        print(f"Inspection failed: {e}",file=sys.stderr)
        return 1
    text=json.dumps(result,ensure_ascii=False,indent=2)
    if args.out:
        args.out.parent.mkdir(parents=True,exist_ok=True)
        args.out.write_text(text,encoding="utf-8")
        print(args.out)
    else:
        print(text)
    return 0

if __name__=="__main__":
    sys.exit(main())
