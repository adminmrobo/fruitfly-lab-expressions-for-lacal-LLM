#!/usr/bin/env python3
"""catalog.json에서 분류 체계(taxonomy.json)를 만들고, 기계용 코드·주소 필드를 catalog에 덧붙인다.

분류 정보는 catalog.json에 이미 있는 인물·화풍·쓰임 값에서만 가져온다(새로 판단하지 않는다).
실행: python3 tools/build_taxonomy.py
"""
import csv, json, os, re, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/"

# 표시 순서와 기계용 코드. 이름은 catalog.json의 값 그대로.
CHARACTERS = [("하루", "haru"), ("시아", "sia"), ("모아", "moa"), ("작화선생", "teacher"),
              ("박사", "doctor"), ("X1", "x1"), ("X2", "x2"), ("X3", "x3")]
GROUP = ("여러 명", "group")
# 만든 도구: 기록이 있는 것만 적는다(없으면 빈 값 = 기록 없음)
ENGINES = [("qwen-image-2.1", "Qwen-Image-2.1 · 로컬"), ("gpt-image", "GPT-6.2 Sol · ChatGPT ImageGen"), ("", "기록 없음")]
USES = [("착장", "outfit"), ("동작 포즈", "pose"), ("표정", "expression"),
        ("턴어라운드·설정 시트", "turnaround"), ("16:9 키프레임 바탕", "keyframe")]
STYLES = [("셀·애니(기본)", "cel"), ("실사풍 애니", "anime_real"), ("90년대 마법소녀풍", "magical90"),
          ("수채 동화풍(지브리풍)", "watercolor"), ("반실사", "semi_real"), ("픽셀(16비트)", "pixel"),
          ("웹툰·라인아트(흑백 선화)", "lineart")]

C2 = dict(CHARACTERS + [GROUP]); U2 = dict(USES); S2 = dict(STYLES)


def tag_item(alt, vocab):
    """그림 설명(alt)에서 낱말 사전에 맞는 태그를 찾는다. 뒤에 '없'이 오면 건너뛴다."""
    out = {a["code"]: [] for a in vocab["axes"]}
    for t in vocab["tags"]:
        for pat in t["match"]:
            hit = False
            for m in re.finditer(pat, alt):
                if "없" in alt[m.end():m.end() + 4]:
                    continue
                around = alt[max(0, m.start() - 8):m.end() + 4]
                if any(x in around for x in t.get("exclude", [])):
                    continue
                hit = True
                break
            if hit:
                out[t["axis"]].append(t["code"])
                break
    return out


def main():
    vocab = json.load(open(os.path.join(ROOT, "tools", "tags_vocab.json"), encoding="utf-8"))
    path = os.path.join(ROOT, "catalog.json")
    items = json.load(open(path, encoding="utf-8"))
    unknown = []
    for r in items:
        names = r["characters"].split("·")
        solo = len(names) == 1 and r["characters"] != GROUP[0]
        for n in names:
            if n not in C2:
                unknown.append((r["id"], "인물", n))
        if r["style"] not in S2: unknown.append((r["id"], "화풍", r["style"]))
        if r["use"] not in U2: unknown.append((r["id"], "쓰임", r["use"]))
        r["branch"] = C2.get(names[0]) if solo else "group"
        r["character_codes"] = [C2.get(n, n) for n in names]
        r["style_code"] = S2.get(r["style"], r["style"])
        r["use_code"] = U2.get(r["use"], r["use"])
        alt = r.get("alt") or ""
        r.setdefault("engine", "")
        r.setdefault("qc", "")
        if r["engine"] not in dict(ENGINES):
            unknown.append((r["id"], "도구", r["engine"]))
        r["tags"] = tag_item(alt + " / " + (r.get("origin_path") or ""), vocab)
        if alt.startswith("참고 R"):
            # 참고 그림 설명뿐이면 구도·자세·분위기만 믿는다(옷·소품은 바꿔 그렸다)
            r["tags"]["outfit"] = []
            r["tags"]["prop"] = []
        r["image_url"] = BASE_URL + r["image"]
        r["prompt_url"] = (BASE_URL + r["prompt"]) if r.get("prompt") else ""
    if unknown:
        raise SystemExit("분류 목록에 없는 값: %s" % unknown[:20])

    json.dump(items, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    cols = list(items[0].keys())
    with open(os.path.join(ROOT, "catalog.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for r in items:
            w.writerow({k: ("|".join(v) if isinstance(v, list) else (" ".join("%s:%s" % (a, c) for a, cs in v.items() for c in cs) if isinstance(v, dict) else v)) for k, v in r.items()})

    # 나무: 인물(혼자 나온 그림) → 쓰임 → 화풍, 그리고 여러 명 → 쓰임 → 화풍
    cnt = collections.Counter((r["branch"], r["use_code"], r["style_code"]) for r in items)
    def node_for(code, name):
        uses = []
        for un, uc in USES:
            styles = [{"code": sc, "name": sn, "count": cnt[(code, uc, sc)]} for sn, sc in STYLES]
            uses.append({"code": uc, "name": un, "count": sum(s["count"] for s in styles),
                         "styles": [s for s in styles if s["count"]],
                         "missing_styles": [s["name"] for s in styles if not s["count"]]})
        return {"code": code, "name": name, "count": sum(u["count"] for u in uses), "uses": uses}

    tree = [node_for(c, n) for n, c in CHARACTERS] + [node_for(GROUP[1], GROUP[0])]
    # 해시태그: 축마다 태그 이름·코드·장수, 태그가 하나도 없는 그림 수
    tagc = collections.Counter((a, c) for r in items for a, cs in r["tags"].items() for c in cs)
    hashtags = []
    for a in vocab["axes"]:
        ts = [{"code": t["code"], "name": t["name"], "count": tagc[(a["code"], t["code"])]}
              for t in vocab["tags"] if t["axis"] == a["code"]]
        hashtags.append({"code": a["code"], "name": a["name"], "tags": ts,
                         "untagged": sum(1 for r in items if not r["tags"][a["code"]])})
    # 소개 카드용 대표 그림 석 장: 앞장은 인물이 잘 보이는 착장 그림, 뒷장 둘은 배경이 있는 그림(서로 다른 원본)
    cast = {}
    try:
        from PIL import Image
        def corner(path):
            im = Image.open(os.path.join(ROOT, path)).convert("L").resize((40, 60))
            px = [im.getpixel((x, y)) for x in (1, 2, 37, 38) for y in (1, 2, 57, 58)]
            return sum(px) / len(px)
        for n in tree:
            g = [r for r in items if r["branch"] == n["code"] and r["height"] >= r["width"]]
            nonpix = [r for r in g if r["style_code"] != "pixel"] or g
            skip = ("크로키", "실루엣", "회색", "소체", "조형", "시안", "배색", "비교", "참고 R", "과정", "주문서")
            def good(r):
                a = r.get("alt") or ""
                return a and "전신" in a and not any(w in a for w in skip)
            front = (next((r for r in nonpix if r["source_repo"] == "drawing_lab_11" and good(r)), None)
                     or next((r for r in nonpix if r["use_code"] == "outfit" and good(r)), None)
                     or next((r for r in nonpix if r["use_code"] == "outfit" and r["style_code"] == "cel"), nonpix[0] if nonpix else None))
            picks, used = [], {front["source_repo"]} if front else set()
            for r in sorted(nonpix, key=lambda r: corner(r["image"])):
                if len(picks) == 2: break
                if r is front or r["source_repo"] in used: continue
                if corner(r["image"]) > 225: break
                picks.append(r); used.add(r["source_repo"])
            for r in nonpix:
                if len(picks) == 2: break
                if r is not front and r not in picks: picks.append(r)
            cast[n["code"]] = [r["id"] for r in picks] + ([front["id"]] if front else [])
    except ImportError:
        pass
    tax = {
        "order": ["character", "use", "style"],
        "note": "인물 갈래는 그 인물 혼자 나온 그림만 센다. 두 명 이상 나온 그림은 '여러 명' 갈래에 있다. 0장인 갈래는 지우지 않고 count 0으로 둔다(없으면 채우지 않는다).",
        "total": len(items),
        "facets": {
            "character": [{"code": c, "name": n} for n, c in CHARACTERS + [GROUP]],
            "use": [{"code": c, "name": n} for n, c in USES],
            "style": [{"code": c, "name": n} for n, c in STYLES],
            "engine": [{"code": c, "name": n, "count": sum(1 for r in items if (r.get("engine") or "") == c)} for c, n in ENGINES],
        },
        "tree": tree,
        "hashtags": hashtags,
        "cast": cast,
        "hashtag_note": "해시태그는 그림 설명(alt)과 원본 파일 경로(origin_path) 낱말에서만 뽑았다(tools/tags_vocab.json). 설명이 '참고 R…'로 시작하는 그림(참고 그림 설명뿐)은 동작·분위기만 붙인다. 설명이 빈 그림은 태그가 없다.",
    }
    json.dump(tax, open(os.path.join(ROOT, "taxonomy.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("catalog %d장, taxonomy.json 갱신" % len(items))
    for h in hashtags:
        print(" #%s 태그 없음 %d장 |" % (h["name"], h["untagged"]), " ".join("%s %d" % (t["name"], t["count"]) for t in h["tags"]))
    for t in tree:
        print(" ", t["name"], t["count"], "|", " ".join("%s %d" % (u["name"], u["count"]) for u in t["uses"]))


if __name__ == "__main__":
    main()
