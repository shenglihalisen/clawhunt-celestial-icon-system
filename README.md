# 星图观测台 · 天文线性图标系统

![首屏截图](evidence/shot_1440.png)

![768px](evidence/shot_768.png) · ![390px](evidence/shot_390.png)


给一款天文观测记录产品做的 24 枚线性图标：24×24 网格、1.5 px 描边、圆头圆角，四组各 6 枚（仪器 / 天体 / 观测 / 星表）。打开 `solution/index.html` 可以检索、切分组、调尺寸和描边、切明暗主题、看构造线、点图标看源码、导出 Sprite 和几何 JSON。

## 怎么跑

双击 `solution/index.html`，或者 `cd solution && python -m http.server 8000`。

## 仓库里有什么

- `task/brief.md` —— 需求书（R1–R11，从初稿到定稿）
- `inputs/data/icons.json` —— 24 枚图标的几何定义（原语列表，带角色 p / s / a / d）
- `inputs/design/spec.md` —— 量化规范（网格 / 描边 / 安全区 / 调色）；`reference.png` 是 1440×900 参考截图
- `solution/` —— `index.html` / `styles.css` / `app.js` / `data.js`（由 `tools/build_data_js.py` 生成）
- `rubric.md` —— 评分表（V1–V5 / F1–F6 / Q1–Q6）
- `tools/` —— `gen_icons.py`（生成几何）、`build_data_js.py`、`capture_reference.py`、`verify.py`

## 实测

| 项 | 结果 |
|---|---|
| `python tools/verify.py` | 72/72 |
| 参考截图相似度 | 1.0000 |
| 确定性截图 SHA-256 | `3e5868c5…`（两次独立加载相同） |
| 聚合哈希（JS vs Python） | `c3407bb5`，一致 |
| 图标数量 | 24 枚，4 组 × 6 |
| 视口 | 390 / 768 / 1440 无横向滚动 |

## 说明

- 颜色只用四个语义角色：`p` 主轮廓、`s` 辅助结构、`a` 强调（星辉金）、`d` 强调实心点；暗 / 亮两套调色板。
- 单图标的 SVG 字符串在 JS 和 Python 里各算一遍，要逐字符一致，所以数字格式（写 12 而不是 12.0）得统一。
- 聚合哈希是 FNV-1a 32 位，JS 侧用 `Math.imul` 防溢出。
- 其余交互细节见 `solution/README.md`。

> 逐条验收自查：[ACCEPTANCE.md](ACCEPTANCE.md)

## 已知边界

- 图标几何由 `tools/gen_icons.py` 参数化生成，改几何需重跑生成与打包脚本。
- 暗/亮两套主题的色值写死在 `app.js` 的调色表里，未做对比度自动检测。

## 授权

MIT。几何、规范、参考图均为原创，没有第三方图标库。详见 `PROVENANCE.md`。

---

**English.** A 24-icon line system for an astronomy observation app: 24×24 grid, 1.5 px strokes, round caps, four groups of six (instruments, celestial bodies, observing, star charts). Search, group filter, size/stroke switches, dark/light themes, construction guides, per-icon SVG copy, and sprite/JSON export. `python tools/verify.py` runs 72 checks, including an aggregate hash that matches between JS and Python. MIT.
