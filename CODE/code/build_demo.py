# -*- coding: utf-8 -*-
"""生成中英对照的单文件 web demo：输入一个字，返回八个评估术语的分值与状态。

    python code/build_demo.py

源仓库布局下输出 demo/index.html；artifact 布局下会自动从 DATA/results 和
DATA/scores 读取依赖。数据内嵌，无需服务器，双击即可打开。
"""
import csv
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
OUT = os.environ.get("DEMO_OUT", os.path.join(ROOT, "demo", "index.html"))

AX = ["Turn", "Weight", "Linkage", "Density", "Exposure", "Tilt", "Spread", "Ending"]
CN = {
    "Turn": "折转",
    "Weight": "轻重",
    "Linkage": "连绵",
    "Density": "疏密",
    "Exposure": "藏露",
    "Tilt": "欹正",
    "Spread": "收放",
    "Ending": "收笔",
}

DATA_CANDIDATES = [
    os.environ.get("DATA_DIR"),
    os.path.join(ROOT, "data"),
    os.path.join(ROOT, "DATA", "results"),
    os.path.join(ROOT, "DATA", "scores"),
    os.path.join(ROOT, "DATA", "annotations"),
]


def data_path(filename):
    for directory in DATA_CANDIDATES:
        if not directory:
            continue
        candidate = os.path.join(directory, filename)
        if os.path.exists(candidate):
            return candidate
    searched = "\n  ".join(d for d in DATA_CANDIDATES if d)
    raise FileNotFoundError(f"Cannot find {filename}. Searched:\n  {searched}")


def read_csv(filename):
    with open(data_path(filename), encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


ev = {r["axis"]: r for r in read_csv("eval_axes.csv")}
sc = {}
for r in read_csv("script_composition.csv"):
    if r.get("version") == "v10":
        sc[r["axis"]] = float(r["eta2"])

meta = {}
for a in AX:
    row = ev.get(CN[a])
    ws = float(row["within_script"]) if row and row["within_script"] else None
    delta = (
        float(row["loo_calligrapher"]) - float(row["loo_script"])
        if row and row["within_script"]
        else None
    )
    if ws is None:
        verdict = "retired"
    elif ws >= .69 and delta is not None and delta <= .05:
        verdict = "knob"
    elif delta is not None and delta >= .15:
        verdict = "context"
    elif ws < .60:
        verdict = "avoid"
    else:
        verdict = "moderate"
    meta[a] = {
        "ws": ws,
        "delta": delta,
        "eta2": sc.get(CN[a]),
        "verdict": verdict,
    }

rows = []
carrier_dir = {"帖": "tie", "碑": "bei"}
for r in read_csv("predicted_scores_6818_v10.csv"):
    carrier = carrier_dir.get(r.get("carrier", ""), "")
    image_path = ""
    if carrier:
        image_path = "../DATA/corpus/{}/{}/{}".format(
            carrier, r["work_id"], r["file"]
        )
    d = {
        "c": r["file"].rsplit(".", 1)[0],
        "w": r["work_id"],
        "s": r["script"],
        "k": r["calligrapher"],
        "img": image_path,
    }
    d["v"] = [round(float(r[CN[a]]), 3) for a in AX]
    d["st"] = [1 if r[CN[a] + "状态"] == "可用" else 0 for a in AX]
    rows.append(d)

data = {"axes": AX, "namesZh": CN, "meta": meta, "rows": rows}
os.makedirs(os.path.dirname(OUT), exist_ok=True)

head = r"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>CalligraphyBench Demo · 书法风格术语可计算性</title>
  <style>
    :root {
      --ink: #222;
      --muted: #777;
      --line: #e5e1da;
      --accent: #0b5cad;
      --bg: #faf9f7;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: "Microsoft YaHei", "PingFang SC", system-ui, -apple-system, sans-serif;
      background: var(--bg);
      color: var(--ink);
    }
    header {
      padding: 26px 32px 14px;
      border-bottom: 1px solid var(--line);
      background: #fff;
    }
    h1 { margin: 0 0 8px; font-size: 22px; line-height: 1.35; }
    .h1-en { display: block; margin-top: 4px; font-size: 14px; font-weight: 500; color: #555; }
    .sub { color: #555; font-size: 13px; line-height: 1.8; max-width: 1050px; }
    .sub .en { display: block; margin: 0 0 6px; color: var(--muted); }
    .wrap { padding: 22px 32px 34px; max-width: 1120px; }
    .search-line { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
    input[type=text], select {
      font-size: 14px;
      padding: 9px 12px;
      border: 1px solid #ccc;
      border-radius: 6px;
      background: #fff;
      color: var(--ink);
    }
    input[type=text] { width: 190px; font-size: 18px; }
    select { max-width: 230px; }
    .search-hint { color: var(--muted); font-size: 12px; }
    #hits { display: flex; flex-wrap: wrap; gap: 6px; margin: 14px 0; }
    .hit {
      padding: 4px 10px;
      border: 1px solid #ddd;
      border-radius: 14px;
      background: #fff;
      cursor: pointer;
      font-size: 13px;
    }
    .hit:hover, .hit.active { border-color: var(--accent); color: var(--accent); }
    .card {
      background: #fff;
      border: 1px solid var(--line);
      border-radius: 10px;
      padding: 20px 22px;
      margin-top: 16px;
      display: none;
    }
    .glyph {
      font-size: 64px;
      line-height: 1;
      margin-right: 20px;
      float: left;
      width: 112px;
      height: 112px;
      display: flex;
      align-items: center;
      justify-content: center;
      background: #f7f5f0;
      border: 1px solid var(--line);
      border-radius: 8px;
      overflow: hidden;
    }
    .glyph img { width: 100%; height: 100%; object-fit: contain; display: block; }
    .glyph .fallback { display: none; }
    .meta { color: var(--muted); font-size: 13px; line-height: 1.7; }
    .meta .en { display: block; margin-left: 0; }
    .axes { clear: both; padding-top: 14px; }
    .axis {
      display: grid;
      grid-template-columns: 142px 270px 54px 178px 1fr;
      align-items: center;
      gap: 10px;
      margin: 10px 0;
      font-size: 13px;
    }
    .axis .name { line-height: 1.45; }
    .axis .zh { display: block; margin-left: 0; color: var(--muted); }
    .bar {
      display: block;
      height: 12px;
      background: #eee;
      border-radius: 6px;
      overflow: hidden;
    }
    .bar i { display: block; height: 100%; background: var(--accent); }
    .val { text-align: right; font-variant-numeric: tabular-nums; }
    .tag {
      display: inline-block;
      width: fit-content;
      min-width: 118px;
      padding: 4px 9px;
      border-radius: 11px;
      font-size: 12px;
      line-height: 1.35;
      text-align: center;
      white-space: normal;
    }
    .tag span { display: block; }
    .tag .tag-en { margin-top: 1px; opacity: .76; font-size: 10px; }
    .knob { background: #e3f2e6; color: #1d6b33; }
    .context { background: #fff3dc; color: #8a5a00; }
    .avoid { background: #fde8e6; color: #9b2c20; }
    .moderate { background: #eef1f6; color: #3a4a63; }
    .und { background: #f1f1f1; color: #999; }
    .eta { color: var(--muted); font-variant-numeric: tabular-nums; }
    .legend {
      margin-top: 26px;
      padding: 16px 18px;
      background: #fff;
      border: 1px solid var(--line);
      border-radius: 10px;
      font-size: 13px;
      color: #555;
      line-height: 1.9;
    }
    .legend b { color: var(--ink); }
    .legend .en { display: block; margin-left: 0; color: var(--muted); }
    .legend p { margin: 7px 0; }
    @media (max-width: 760px) {
      header, .wrap { padding-left: 18px; padding-right: 18px; }
      .axis { grid-template-columns: 1fr; gap: 5px; }
      .bar { max-width: 280px; }
    }
  </style>
</head>
<body>
<header>
  <h1>
    CalligraphyBench：哪些书法风格术语可计算？
    <span class="h1-en">Which Chinese Calligraphy Style Attributes Are Computable?</span>
  </h1>
  <div class="sub">
    输入一个汉字，查看对应书法 crop、8 个进入探针评估的风格术语分数、书体依赖和建议用途。
    <span class="en">Enter a character to inspect its released calligraphy crop, probe scores, script dependence, and recommended use for eight evaluated attributes.</span>
    数据来自 6,818 个字的全库发布模型分数（MobileNetV3-small）；分值为正例概率，“未定”表示该字的模型置信状态未通过发布阈值。
    <span class="en">Scores cover all 6,818 glyphs from the released MobileNetV3-small checkpoint. A score is the positive-class probability; “uncertain” means the per-character release confidence gate was not passed.</span>
  </div>
</header>

<div class="wrap">
  <div class="search-line">
    <input type="text" id="q" placeholder="输入汉字 / Character" autocomplete="off" aria-label="Enter a Chinese character">
    <select id="scriptFilter" aria-label="Filter by script">
      <option value="">全部书体 / All scripts</option>
      <option value="楷书">楷书 / standard</option>
      <option value="行书">行书 / running</option>
      <option value="草书">草书 / cursive</option>
      <option value="隶书">隶书 / clerical</option>
      <option value="篆书">篆书 / seal</option>
    </select>
    <select id="axisFilter" aria-label="Filter attribute category">
      <option value="">全部术语 / All attributes</option>
      <option value="knob">可当旋钮 / cross-script knobs</option>
      <option value="context">仅书体内 / within-script only</option>
      <option value="moderate">中等 / moderate</option>
      <option value="avoid">不建议 / not recommended</option>
    </select>
    <span class="search-hint">例如：永、書、风 · e.g. 永, 書, 风</span>
  </div>
  <div id="hits"></div>

  <div class="card" id="card">
    <div class="glyph" id="g"></div>
    <div class="meta" id="m"></div>
    <div class="axes" id="axes"></div>
  </div>

  <div class="legend" id="legend"></div>
</div>

<script>
const DATA = __DATA__;
const AX = DATA.axes;
const ZH = DATA.namesZh;
const META = DATA.meta;

const SCRIPT_EN = {
  "楷书": "standard",
  "行书": "running",
  "草书": "cursive",
  "隶书": "clerical",
  "篆书": "seal"
};

const LX = {
  knob:     ["可当旋钮", "cross-script knob"],
  context:  ["仅书体内", "within-script only"],
  avoid:    ["不建议", "not recommended"],
  moderate: ["中等", "moderate"],
  retired:  ["未评估", "not evaluated"],
  und:      ["未定", "uncertain"]
};

function bilingual(zh, en) {
  return zh + ' <span class="en">' + en + "</span>";
}

function scriptLabel(s) {
  return SCRIPT_EN[s] ? s + " / " + SCRIPT_EN[s] : s;
}

document.getElementById("legend").innerHTML =
  "<p><b>怎么读 / How to read</b></p>" +
  "<p>· " + bilingual(
    "分值是该术语的正例概率；灰色“未定”表示发布模型对该字的置信度不足。",
    "The bar is the positive-class probability; gray “uncertain” means low per-character release confidence."
  ) + "</p>" +
  "<p>· <span class='tag knob'>可当旋钮 / cross-script knob</span> " + bilingual(
    "书体内 AUC 较高且书体依赖较小，可作为较稳定的跨书体控制信号。",
    "Relatively high within-script AUC with small script dependence; a stable cross-script control signal."
  ) + "</p>" +
  "<p>· <span class='tag context'>仅书体内 / within-script only</span> " + bilingual(
    "离开已知书体后性能明显下降，更适合在固定书体内部比较。",
    "Performance drops when script is held out; use mainly within a known script."
  ) + "</p>" +
  "<p>· <span class='tag avoid'>不建议 / not recommended</span> " + bilingual(
    "当前视觉探针性能不足，暂不建议直接作为生成标签。",
    "The current visual probe is too weak for direct use as a generation label."
  ) + "</p>" +
  "<p>· <span class='tag moderate'>中等 / moderate</span> " + bilingual(
    "存在一定视觉信号，但迁移性或信度证据仍不完整。",
    "Some visual signal exists, but transportability or reliability evidence remains incomplete."
  ) + "</p>" +
  "<p>· η² " + bilingual(
    "表示书体解释的分数方差比例；数值越大，分数越可能在识别书体而非局部笔法。",
    "is the fraction of score variance explained by script; larger values indicate stronger script-level confounding."
  ) + "</p>";

const q = document.getElementById("q");
const scriptFilter = document.getElementById("scriptFilter");
const axisFilter = document.getElementById("axisFilter");
let currentCh = "";
let currentRow = null;

function find(ch) {
  currentCh = ch;
  const script = scriptFilter.value;
  let hits = DATA.rows.filter(r => r.c === ch);
  if (script) hits = hits.filter(r => r.s === script);
  hits = hits.slice(0, 24);

  const box = document.getElementById("hits");
  box.innerHTML = "";
  if (!hits.length) {
    currentRow = null;
    document.getElementById("card").style.display = "none";
    box.innerHTML = "<span class='sub'>" + bilingual("没有匹配字符或书体。", "No matching character or script.") + "</span>";
    return false;
  }

  if (!currentRow || !hits.includes(currentRow)) currentRow = hits[0];

  hits.forEach((r) => {
    const el = document.createElement("span");
    el.className = "hit";
    if (r === currentRow) el.classList.add("active");
    el.textContent = r.w + " · " + scriptLabel(r.s);
    el.onclick = () => {
      currentRow = r;
      document.querySelectorAll(".hit").forEach(x => x.classList.remove("active"));
      el.classList.add("active");
      show(r);
    };
    box.appendChild(el);
  });
  show(currentRow);
  return true;
}

function show(r) {
  currentRow = r;
  document.getElementById("card").style.display = "block";

  const glyph = document.getElementById("g");
  glyph.innerHTML = "";
  const fallback = document.createElement("span");
  fallback.className = "fallback";
  fallback.textContent = r.c;
  fallback.style.display = r.img ? "none" : "block";
  glyph.appendChild(fallback);

  if (r.img) {
    const img = document.createElement("img");
    img.alt = r.c + " / " + r.w;
    img.onload = () => {
      img.style.display = "block";
      fallback.style.display = "none";
    };
    img.onerror = () => {
      img.remove();
      fallback.style.display = "block";
    };
    img.src = encodeURI(r.img);
    glyph.insertBefore(img, fallback);
  }

  document.getElementById("m").innerHTML =
    r.w + " · " + scriptLabel(r.s) + " · " + r.k +
    '<span class="en">work / script / calligrapher · released corpus crop</span>';

  const box = document.getElementById("axes");
  box.innerHTML = "";
  const category = axisFilter.value;

  AX.forEach((a, i) => {
    const m = META[a];
    if (category && m.verdict !== category) return;

    const p = r.v[i];
    const ok = r.st[i];
    const verdict = ok ? m.verdict : "und";
    const label = LX[verdict] || LX.moderate;

    const row = document.createElement("div");
    row.className = "axis";

    const name = document.createElement("span");
    name.className = "name";
    name.innerHTML = a + '<span class="zh">' + ZH[a] + "</span>";

    const bar = document.createElement("span");
    bar.className = "bar";
    const fill = document.createElement("i");
    fill.style.width = Math.round(p * 100) + "%";
    bar.appendChild(fill);

    const val = document.createElement("span");
    val.className = "val";
    val.textContent = p.toFixed(2);

    const tag = document.createElement("span");
    tag.className = "tag " + verdict;
    tag.innerHTML =
      "<span class='tag-zh'>" + label[0] + "</span>" +
      "<span class='tag-en'>" + label[1] + "</span>";

    const eta = document.createElement("span");
    eta.className = "eta";
    eta.textContent = m.eta2 !== null && m.eta2 !== undefined
      ? "η² " + m.eta2.toFixed(2)
      : "";

    row.append(name, bar, val, tag, eta);
    box.appendChild(row);
  });

  if (!box.children.length) {
    const empty = document.createElement("div");
    empty.className = "meta";
    empty.textContent = "该筛选下没有术语。 / No attributes match this filter.";
    box.appendChild(empty);
  }
}

q.addEventListener("input", () => {
  const v = q.value.trim();
  currentRow = null;
  if (v) find(Array.from(v)[0]);
});

scriptFilter.addEventListener("change", () => {
  if (currentCh) find(currentCh);
});

axisFilter.addEventListener("change", () => {
  if (currentRow) show(currentRow);
});
</script>
</body>
</html>
"""

html = head.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(html)

print("wrote", OUT, "%.1f MB" % (os.path.getsize(OUT) / 1e6))
