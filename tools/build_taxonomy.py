#!/usr/bin/env python3
"""catalog.json에서 분류 체계(taxonomy.json)를 만들고, 기계용 코드·주소 필드를 catalog에 덧붙인다.

분류 정보는 catalog.json에 이미 있는 인물·화풍·쓰임 값에서만 가져온다(새로 판단하지 않는다).
실행: python3 tools/build_taxonomy.py
"""
import csv, json, os, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/"

# 표시 순서와 기계용 코드. 이름은 catalog.json의 값 그대로.
CHARACTERS = [("하루", "haru"), ("시아", "sia"), ("모아", "moa"), ("작화선생", "teacher"),
              ("박사", "doctor"), ("X1", "x1"), ("X2", "x2"), ("X3", "x3")]
GROUP = ("여러 명", "group")
USES = [("착장", "outfit"), ("동작 포즈", "pose"), ("표정", "expression"),
        ("턴어라운드·설정 시트", "turnaround"), ("16:9 키프레임 바탕", "keyframe")]
STYLES = [("셀·애니(기본)", "cel"), ("실사풍 애니", "anime_real"), ("90년대 마법소녀풍", "magical90"),
          ("수채 동화풍(지브리풍)", "watercolor"), ("반실사", "semi_real"), ("픽셀(16비트)", "pixel"),
          ("웹툰·라인아트(흑백 선화)", "lineart")]

C2 = dict(CHARACTERS + [GROUP]); U2 = dict(USES); S2 = dict(STYLES)


def main():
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
            w.writerow({k: ("|".join(v) if isinstance(v, list) else v) for k, v in r.items()})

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
    tax = {
        "order": ["character", "use", "style"],
        "note": "인물 갈래는 그 인물 혼자 나온 그림만 센다. 두 명 이상 나온 그림은 '여러 명' 갈래에 있다. 0장인 갈래는 지우지 않고 count 0으로 둔다(없으면 채우지 않는다).",
        "total": len(items),
        "facets": {
            "character": [{"code": c, "name": n} for n, c in CHARACTERS + [GROUP]],
            "use": [{"code": c, "name": n} for n, c in USES],
            "style": [{"code": c, "name": n} for n, c in STYLES],
        },
        "tree": tree,
    }
    json.dump(tax, open(os.path.join(ROOT, "taxonomy.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("catalog %d장, taxonomy.json 갱신" % len(items))
    for t in tree:
        print(" ", t["name"], t["count"], "|", " ".join("%s %d" % (u["name"], u["count"]) for u in t["uses"]))


if __name__ == "__main__":
    main()
