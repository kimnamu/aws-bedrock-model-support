#!/usr/bin/env python3
"""Rewrite the generated block of .github/README.md and .github/README.ko.md from docs/data.

The block sits between GEN_START and GEN_END; everything else in the READMEs is hand-written.
It holds no run timestamp, so the files only change (and get committed) when the answers change.
Routing is regions_md.best(), the rule REGIONS.md, the site and the skill use.
usage: python3 src/readme_md.py
"""
import datetime, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from regions_md import best  # noqa: E402

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = "https://kimnamu.github.io/aws-bedrock-model-support/"
GEN_START, GEN_END = "<!-- generated:start -->", "<!-- generated:end -->"
# ponytail: hand-picked families for the cheat sheet; the newest active model of each is shown. Add a family when a new line ships.
FAMILIES = ["Claude Opus", "Claude Sonnet", "Claude Haiku", "Claude Fable", "GPT Astra", "GPT Sol", "Nova Pro", "Nova Lite",
            "Mistral Large", "DeepSeek V", "Qwen Coder Next", "Kimi K", "GLM", "Grok", "MiniMax M"]
RETIRING_ROWS = 12
COLUMNS = ["us-east-1", "us-west-2", "eu-central-1", "eu-west-1", "ap-northeast-1", "ap-northeast-2", "ap-southeast-1", "ap-south-1"]
PARAMS = [("temperature", "`temperature`"), ("top_p", "`topP`"), ("tool_forced", "forced `toolChoice`"),
          ("prefill", "assistant prefill"), ("cache_point", "`cachePoint`"), ("stop_sequences", "`stopSequences`")]
TEXT = {
    "en": {"model": "Model", "which": "Which ID do I call?", "which_note": "`bare` means call the model ID as it is. `us.`, `eu.`, `jp.`, `apac.`, `global.` and so on mean "
                                                        "call the inference profile, which is that prefix plus the model ID. `global.` can be served from any commercial region. "
                                                        "Newest model of each family; every model and region: [REGIONS.md](../REGIONS.md) or the [region pages]({site}region/).",
           "regions": "How each region reaches its models", "regions_note": "Active models callable from each region, by the route the table above would pick.",
           "rh": ["Region", "Models", "Bare ID", "Geo profile", "Global profile only"],
           "params": "Converse parameters that get rejected", "params_note": "One Converse request per parameter from {region}, {date}. "
                                                                            "Accepted only means the API returned no error. Per model: [probes.json]({site}data/probes.json) or the model pages.",
           "ph": ["Parameter", "Rejected by", "Models"], "of": "{n} of {total}",
           "retiring": "Retiring", "retiring_note": "The {n} soonest end-of-life dates, from the API or, when the API still says active, from the AWS docs lifecycle table. Everything: the [Retiring tab]({site}#tab=lifecycle).",
           "th": ["Model", "ID", "Legacy since", "End of life", "Source"], "api": "API", "docs": "AWS docs",
           "new": "New in the last 45 days", "nh": ["Model", "ID", "Released", "Regions"]},
    "ko": {"model": "모델", "which": "어떤 ID를 불러야 하나", "which_note": "`bare`는 모델 ID를 그대로 부르면 된다는 뜻입니다. `us.`, `eu.`, `jp.`, `apac.`, `global.` 같은 접두어는 "
                                                       "그 접두어를 모델 ID 앞에 붙인 inference profile을 부르라는 뜻입니다. `global.`은 모든 상용 리전에서 처리될 수 있습니다. "
                                                       "모델 계열마다 최신 모델만 보여 줍니다. 전체는 [REGIONS.md](../REGIONS.md)나 [리전 페이지]({site}region/)에 있습니다.",
           "regions": "리전별로 모델에 닿는 경로", "regions_note": "각 리전에서 부를 수 있는 활성 모델을 위 표와 같은 규칙으로 나눴습니다.",
           "rh": ["리전", "모델", "맨 ID", "지역 profile", "global profile만"],
           "params": "Converse에서 거부되는 파라미터", "params_note": "{region}에서 파라미터마다 Converse 요청을 하나씩 보낸 결과입니다({date}). "
                                                                   "거부되지 않았다는 것은 오류가 없었다는 뜻일 뿐입니다. 모델별 결과는 [probes.json]({site}data/probes.json)이나 모델 페이지에 있습니다.",
           "ph": ["파라미터", "거부한 모델", "수"], "of": "{total}개 중 {n}개",
           "retiring": "종료 예정", "retiring_note": "종료일이 가까운 {n}개입니다. API 날짜를 쓰고, API는 아직 활성이라는데 AWS 문서 수명주기 표에 올라 있으면 문서 날짜를 씁니다. 전체 목록은 사이트의 [Retiring 탭]({site}#tab=lifecycle)에 있습니다.",
           "th": ["모델", "ID", "Legacy 시작", "종료일", "출처"], "api": "API", "docs": "AWS 문서",
           "new": "최근 45일 사이 새 모델", "nh": ["모델", "ID", "출시일", "리전 수"]},
}


def nb(region):
    return region.replace("-", "\u2011")  # non-breaking hyphen: a narrow column must not split us-east-1 over two lines


def family(name):
    return " ".join(re.sub(r"[\d.]+", " ", name.replace("-", " ")).split())


def table(head, rows):
    return "\n".join(["| " + " | ".join(head) + " |", "|" + "---|" * len(head)] + ["| " + " | ".join(r) + " |" for r in rows])


def route_cell(mid, pid):
    if pid is None:
        return "—"
    if pid == mid:
        return "bare"
    return f"`{pid[: -len(mid)]}`" if pid.endswith("." + mid) else f"`{pid}`"


def render(cat, probes, life, lang):
    t, s = TEXT[lang], {"site": SITE}
    profiles, regions = cat["profiles"], cat["regions"]
    today = cat["generated_at"][:10]
    act = {mid: {**m, "_id": mid} for mid, m in cat["models"].items() if m.get("status") == "ACTIVE"}
    routes = {mid: {r: best(m, r, profiles) for r in regions} for mid, m in act.items()}
    callable_ = {mid for mid, rs in routes.items() if any(p for p, _ in rs.values())}
    out = [GEN_START, ""]

    newest = {}
    for mid in sorted(callable_):
        m = act[mid]
        if "TEXT" in m["output"] and m["converse"] and mid.count(":") < 2:  # skip context-window variants like nova-lite-v1:0:300k
            f = family(m["name"] or mid)
            if f in FAMILIES and (m.get("released") or "") > (newest.get(f, {}).get("released") or ""):
                newest[f] = m
    rows = [[f"{m['name']}<br>`{m['_id']}`"] + [route_cell(m["_id"], routes[m["_id"]].get(r, (None,))[0]) for r in COLUMNS]
            for f in FAMILIES if (m := newest.get(f))]
    out += [f"### {t['which']}", "", t["which_note"].format(**s), "",
            table([t["model"]] + [f"[{nb(r)}]({SITE}region/{r}/)" for r in COLUMNS], rows), ""]

    rrows = []
    for r in regions:
        kinds = [routes[mid][r][1] for mid in callable_ if routes[mid][r][0]]
        bare, glob = kinds.count("in-region"), kinds.count("global profile")
        rrows.append([f"[{r}]({SITE}region/{r}/)", str(len(kinds)), str(bare), str(len(kinds) - bare - glob), str(glob)])
    out += [f"### {t['regions']}", "", t["regions_note"], "", table(t["rh"], rrows), ""]

    if probes:
        ok = {k: v for k, v in probes["models"].items() if not v.get("baseline")}
        name = lambda k: (cat["models"].get(k) or {}).get("name") or k
        prow, seen = [], {}
        for key, label in PARAMS:
            rej = tuple(sorted((k for k, v in ok.items() if not v["results"].get(key, [True])[0]), key=name))
            if rej in seen:  # temperature and topP are usually rejected by the same models: one row
                seen[rej][0] += ", " + label
            elif rej:
                who = ", ".join(name(k) for k in rej) if len(rej) <= 25 else "—"
                seen[rej] = [label, who, t["of"].format(n=len(rej), total=len(ok))]
                prow.append(seen[rej])
        out += [f"### {t['params']}", "", t["params_note"].format(region=probes.get("region", ""), date=probes.get("measured_at", "")[:10], **s), "",
                table(t["ph"], prow), ""]

    ret = []
    for mid, m in cat["models"].items():
        if mid.count(":") >= 2:  # context-window variant, same dates as its base model
            continue
        if m.get("status") == "LEGACY" and (m.get("eol") or "")[:10] >= today:
            ret.append([m["name"] or mid, f"`{mid}`", (m.get("legacy") or "")[:10], m["eol"][:10], t["api"]])
        elif m.get("status") == "ACTIVE" and mid in callable_ and (life or {}).get(mid):
            eol = max((d["eol"] or "" for d in life[mid]), default="")
            if eol >= today:
                ret.append([m["name"] or mid, f"`{mid}`", min((d["legacy"] or "" for d in life[mid]), default=""), eol, t["docs"]])
    ret = sorted(ret, key=lambda r: (r[3], r[0]))[:RETIRING_ROWS]
    if ret:
        out += [f"### {t['retiring']}", "", t["retiring_note"].format(n=len(ret), **s), "", table(t["th"], ret), ""]

    cutoff = (datetime.date.fromisoformat(today) - datetime.timedelta(days=45)).isoformat()
    new = sorted((m for mid, m in act.items() if mid in callable_ and (m.get("released") or "")[:10] >= cutoff),
                 key=lambda m: m["released"], reverse=True)
    if new:
        out += [f"### {t['new']}", "", table(t["nh"], [[m["name"], f"`{m['_id']}`", m["released"][:10],
                                                         str(sum(1 for p, _ in routes[m["_id"]].values() if p))] for m in new]), ""]
    return "\n".join(out + [GEN_END])


def splice(text, block):
    a, b = text.index(GEN_START), text.index(GEN_END) + len(GEN_END)
    return text[:a] + block + text[b:]


def main():
    data = os.path.join(ROOT, "docs", "data")
    load = lambda n: json.load(open(os.path.join(data, n))) if os.path.exists(os.path.join(data, n)) else None
    cat, probes, life = load("catalog.json"), load("probes.json"), (load("lifecycle.json") or {}).get("models")
    for lang, name in (("en", "README.md"), ("ko", "README.ko.md")):
        p = os.path.join(ROOT, ".github", name)
        with open(p) as f:
            old = f.read()
        new = splice(old, render(cat, probes, life, lang))
        if new != old:
            with open(p + ".tmp", "w") as f:
                f.write(new)
            os.replace(p + ".tmp", p)
            print(f"readme_md: {name} updated")
    return 0


if __name__ == "__main__":
    sys.exit(main())
