#!/usr/bin/env python3
"""연구소 식구 이미지 라이브러리에서 조건에 맞는 참고 그림과 원래 프롬프트를 고른다.

로컬 Qwen이나 다른 AI가 그림을 만들기 전에 참고 그림을 고를 때 쓴다. 표준 라이브러리만 쓴다.

예)
  python3 tools/pick_refs.py --tree                                  # 분류 체계와 장수
  python3 tools/pick_refs.py --who haru --use outfit --style cel     # 조건에 맞는 그림 목록
  python3 tools/pick_refs.py --who 시아 --use pose -n 3 --format md   # 이름으로도 고를 수 있음
  python3 tools/pick_refs.py --who moa --use turnaround --job out/moa_turn   # 작업 폴더 만들기
  python3 tools/pick_refs.py --remote --who sia -n 2 --job out/sia    # 저장소 없이 웹에서 받아 쓰기
  python3 tools/pick_refs.py --who moa --tag sitting --tag "#카페"      # 해시태그로 좁히기(여러 개면 모두 맞는 그림)
  python3 tools/pick_refs.py --tags                                   # 해시태그 목록과 장수
  python3 tools/pick_refs.py --engine qwen-image-2.1 --who sia -n 4    # 로컬 Qwen 2.1로 만든 그림만

코드: 인물 haru sia moa teacher doctor x1 x2 x3 group
      쓰임 outfit pose expression turnaround keyframe
      화풍 cel anime_real magical90 watercolor semi_real pixel lineart
      해시태그 축 pose(동작) outfit(착장) prop(소품) mood(분위기) — 코드는 --tags로 본다
"""
import argparse, json, os, random, shutil, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://adminmrobo.github.io/fruitfly-lab-expressions-for-lacal-LLM/"

RULES = [
    "참고 그림은 이 라이브러리의 그림만 붙인다. 연구소 착장(하루 후드티·흰 가운, 시아 메이드복·앞치마, 모아 카멜 카디건·앞치마, 작화선생 회색 작업 셔츠, 박사 흰 가운·조끼) 기본 그림은 붙이지 않는다.",
    "같은 옷을 이어 그릴 때는 같은 원본 묶음(source_path가 이웃한 그림)을 함께 쓴다.",
    "모든 인물은 성인이다. 수위는 방송 수준까지.",
    "그림 안에 글자·숫자·로고를 넣지 않는다.",
    "원하는 조건의 그림이 없으면 다른 것으로 채우지 말고 없다고 보고한다(TODO.md).",
]


def load(name, remote):
    if remote:
        with urllib.request.urlopen(BASE_URL + name, timeout=60) as f:
            return json.load(f)
    return json.load(open(os.path.join(ROOT, name), encoding="utf-8"))


def resolve(value, facet, tax):
    """코드나 이름을 코드로 바꾼다."""
    if value is None:
        return None
    for f in tax["facets"][facet]:
        if value in (f["code"], f["name"]) or value.lower() == f["code"]:
            return f["code"]
    names = ", ".join("%s(%s)" % (f["code"], f["name"]) for f in tax["facets"][facet])
    sys.exit("'%s' — %s 목록에 없는 값입니다. 쓸 수 있는 값: %s" % (value, facet, names))


def read_prompt(r, remote):
    if not r.get("prompt"):
        return ""
    if remote:
        try:
            with urllib.request.urlopen(r["prompt_url"], timeout=60) as f:
                return f.read().decode("utf-8")
        except Exception:
            return ""
    p = os.path.join(ROOT, r["prompt"])
    return open(p, encoding="utf-8").read() if os.path.exists(p) else ""


def resolve_tag(value, tax):
    """'sitting', 'pose:sitting', '앉기', '#앉기' 모두 'pose:sitting'으로."""
    v = value.lstrip("#").strip()
    for ax in tax["hashtags"]:
        for t in ax["tags"]:
            if v in (t["code"], t["name"], ax["code"] + ":" + t["code"]):
                return ax["code"], t["code"]
    sys.exit("'%s' — 해시태그 목록에 없는 값입니다. python3 tools/pick_refs.py --tags 로 목록을 보세요." % value)


def print_tags(tax):
    print(tax["hashtag_note"])
    for ax in tax["hashtags"]:
        print("\n#%s [%s] — 태그 없는 그림 %d장" % (ax["name"], ax["code"], ax["untagged"]))
        print("  " + ", ".join("%s(%s) %d" % (t["name"], t["code"], t["count"]) for t in ax["tags"] if t["count"]))
        zero = [t["name"] for t in ax["tags"] if not t["count"]]
        if zero:
            print("  없음: " + ", ".join(zero))


def print_tree(tax):
    print("분류 체계: 인물 → 쓰임 → 화풍 (모두 %d장)" % tax["total"])
    for c in tax["tree"]:
        print("\n%s [%s] %d장" % (c["name"], c["code"], c["count"]))
        for u in c["uses"]:
            if not u["count"]:
                print("  - %s [%s]: 없음" % (u["name"], u["code"]))
                continue
            st = ", ".join("%s %d" % (s["name"], s["count"]) for s in u["styles"])
            print("  - %s [%s] %d: %s" % (u["name"], u["code"], u["count"], st))
    print("\n" + tax["note"])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tree", action="store_true", help="분류 체계와 장수만 보여 준다")
    ap.add_argument("--who", help="인물 코드나 이름")
    ap.add_argument("--use", help="쓰임 코드나 이름")
    ap.add_argument("--style", help="화풍 코드나 이름")
    ap.add_argument("--source", help="원본 저장소 이름(예: drawing_lab_15)")
    ap.add_argument("--q", help="그림 설명(alt)에 들어 있는 낱말")
    ap.add_argument("--tag", action="append", default=[], help="해시태그(코드·이름·축:코드). 여러 번 쓰면 모두 맞는 그림만")
    ap.add_argument("--tags", action="store_true", help="해시태그 목록과 장수만 보여 준다")
    ap.add_argument("--engine", help="만든 도구(qwen-image-2.1 또는 qwen2.1·local, gpt-image 또는 gpt). 기록 없는 그림만은 --engine none")
    ap.add_argument("--include-fail", action="store_true", help="로컬 검수 불합격 그림(qc)도 넣는다(기본은 뺀다)")
    ap.add_argument("--with-group", action="store_true", help="그 인물이 다른 사람과 함께 나온 그림도 넣는다")
    ap.add_argument("--has-prompt", action="store_true", help="프롬프트가 있는 그림만")
    ap.add_argument("-n", type=int, default=0, help="몇 장까지(0이면 전부)")
    ap.add_argument("--shuffle", type=int, metavar="SEED", help="섞어서 고른다(같은 SEED면 같은 결과)")
    ap.add_argument("--format", choices=["json", "md", "paths", "urls"], default="json")
    ap.add_argument("--job", metavar="DIR", help="참고 그림·프롬프트·job.json을 담은 작업 폴더를 만든다")
    ap.add_argument("--remote", action="store_true", help="저장소 없이 웹 페이지에서 목록과 그림을 받는다")
    a = ap.parse_args()

    tax = load("taxonomy.json", a.remote)
    if a.tree:
        print_tree(tax); return
    if a.tags:
        print_tags(tax); return
    tags = [resolve_tag(t, tax) for t in a.tag]
    eng = None
    if a.engine:
        e = a.engine.lower().replace(" ", "")
        eng = "" if e in ("none", "기록없음") else ("qwen-image-2.1" if e in ("qwen-image-2.1", "qwen2.1", "qwen21", "local", "로컬", "2.1") else ("gpt-image" if e in ("gpt-image", "gpt") else None))
        if eng is None:
            sys.exit("'%s' — 도구는 qwen-image-2.1, gpt-image, none만 됩니다." % a.engine)
    items = load("catalog.json", a.remote)

    who, use, style = resolve(a.who, "character", tax), resolve(a.use, "use", tax), resolve(a.style, "style", tax)
    L = []
    for r in items:
        if who:
            if who == "group":
                if r["branch"] != "group": continue
            elif not (r["branch"] == who or (a.with_group and who in r["character_codes"])):
                continue
        if use and r["use_code"] != use: continue
        if style and r["style_code"] != style: continue
        if a.source and r["source_repo"] != a.source: continue
        if a.q and a.q not in (r.get("alt") or ""): continue
        if a.has_prompt and not r.get("prompt"): continue
        if any(c not in r.get("tags", {}).get(ax, []) for ax, c in tags): continue
        if eng is not None and (r.get("engine") or "") != eng: continue
        if r.get("qc") and not a.include_fail: continue
        L.append(r)
    if a.shuffle is not None:
        random.Random(a.shuffle).shuffle(L)
    if a.n:
        L = L[:a.n]

    if not L:
        print("조건에 맞는 그림이 없습니다. 다른 그림으로 채우지 말고 TODO.md에 적어 주세요.", file=sys.stderr)
        sys.exit(1)

    keys = ["id", "characters", "style", "use", "tags", "engine", "qc", "width", "height", "alt", "alt_ref", "image", "image_url",
            "prompt", "prompt_url", "source_repo", "source_path"]
    out = [{k: r.get(k, "") for k in keys} for r in L]

    if a.job:
        os.makedirs(os.path.join(a.job, "refs"), exist_ok=True)
        os.makedirs(os.path.join(a.job, "prompts"), exist_ok=True)
        for r, o in zip(L, out):
            dst = os.path.join(a.job, "refs", os.path.basename(r["image"]))
            src = os.path.join(ROOT, r["image"])
            if not a.remote and os.path.exists(src):
                shutil.copyfile(src, dst)
            else:
                urllib.request.urlretrieve(r["image_url"], dst)
            o["ref_file"] = os.path.relpath(dst, a.job)
            text = read_prompt(r, a.remote)
            if text:
                pf = os.path.join(a.job, "prompts", r["id"] + ".txt")
                open(pf, "w", encoding="utf-8").write(text)
                o["prompt_file"] = os.path.relpath(pf, a.job)
        job = {"query": {k: v for k, v in dict(who=who, use=use, style=style, source=a.source, q=a.q,
                                                   tags=[ax + ":" + c for ax, c in tags], engine=eng).items() if v},
               "rules": RULES, "refs": out}
        json.dump(job, open(os.path.join(a.job, "job.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        print("%s에 %d장을 담았습니다 (refs/, prompts/, job.json)" % (a.job, len(out)))
        return

    if a.format == "paths":
        print("\n".join(os.path.join(ROOT, o["image"]) for o in out))
    elif a.format == "urls":
        print("\n".join(o["image_url"] for o in out))
    elif a.format == "md":
        for o in out:
            print("- **%s** %s · %s · %s — %s\n  - 그림: %s\n  - 프롬프트: %s" % (
                o["id"], o["characters"], o["style"], o["use"], o["alt"], o["image_url"], o["prompt_url"] or "(없음)"))
    else:
        print(json.dumps(out, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
