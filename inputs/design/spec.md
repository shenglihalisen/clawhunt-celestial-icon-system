# 星图观测台 · 天文线性图标系统规范（v1.0.0）

## 1. 网格与构造

| 项 | 规定值 |
|---|---|
| 画布 / viewBox | `0 0 24 24` |
| 安全区（padding） | `2.5`（全部坐标落在 `0..24`） |
| 统一描边 | `1.5 px`（交互可切换 `1.25 / 1.5 / 2`） |
| 端点 / 连接 | `round` / `round` |
| 构造基准 | 中心十字 `x=12, y=12`、45° 对角线、半径 `9.5` 构造圆 |
| 图标数量 | `24` 枚，4 组各 6 枚（仪器 / 天体 / 观测 / 星表） |
| 每枚原语数 | `3–6` 个 SVG 几何原语（`line / circle / ellipse / rect / path`） |

## 2. 语义与颜色角色

| role | 含义 | 星夜暗 | 观测纸亮 |
|---|---|---|---|
| `p` | 主轮廓 | `#e6edf7` | `#1b2a41` |
| `s` | 辅助结构 / 刻度 | `#7f93b0` | `#6b7f9e` |
| `a` | 星辉金强调 | `#f0c060` | `#b47a16` |
| `d` | 强调实心点 | `#f0c060` | `#b47a16` |

每枚图标至少含一个 `p` 原语；强调色（`a`/`d`）用于指向观测焦点、星点或指针。

## 3. 目录与命名

- 图标 id 使用小写英文短词，与 `inputs/data/icons.json` 一一对应；导出 symbol 命名为 `ico-<id>`。
- 全部素材与代码由本仓库 `tools/gen_icons.py` 参数化合成，无外部图片、字体、CDN 或第三方库。
- `solution/data.js` 由 `tools/build_data_js.py` 从 `inputs/data/icons.json` 自动生成，运行时不发起网络请求。

## 4. 导出约定

- SVG Sprite：`viewBox="0 0 24 24"`，所有 symbol 统一 `stroke-width="1.5"`。
- 单图标 SVG：带 `data-icon` / `role="img"` / `aria-label`，可直接复制到设计稿。
- JSON：含 `system / version / grid / stroke / icons`。
