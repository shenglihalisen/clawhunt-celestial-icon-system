# 验收自查 / Acceptance checklist · 星图观测台 · 天文线性图标系统

场景：参考设计复刻 · 图标系统复刻（天文线性）· 专家 · 题包目录：本仓库根 · 参考成品入口：`solution/index.html`

## 五条验收标准逐条对照

| 验收标准 | 对应物 | 自检方式 |
|---|---|---|
| 1. 四部分齐全，放一个目录/仓库 | `task/brief.md` · `inputs/` · `solution/` · `rubric.md` | 见 README 的结构说明 |
| 2. 参考成品干净环境可运行、与需求逐条对应 | `solution/index.html`（零依赖、无外链、无外部字体/图片） | 双击 `solution/index.html` |
| 3. rubric 视觉/功能/定量各有可判定条件 | `rubric.md` 的 V1–V5 / F1–F6 / Q1–Q6 + 反向检查 | 每条都有断言名 |
| 4. 素材来源与授权（覆盖训练、允许改写） | `PROVENANCE.md` · `LICENSE`（MIT） | 无外部素材 |
| 5. 属指定场景与题型、不与其他单重复 | `task/brief.md` 首段写明场景与编号 | 与前次/同批题材不重 |

## 一键复验

```bash
python tools/verify.py    # 末行必须是 ALL CHECKS PASSED (72/72)
```

当前实测：**72/72** 条断言全部通过（详见 `verification-evidence.json`）。

## 内容深度（可核对的事实）

- 24 枚原创线性图标，仪器/天体/观测/星表 4 组 × 6；24×24 网格、1.5 px 描边、round 端点
- JS 与 Python 各自生成同一份 SVG 字符串并逐字符比对；聚合哈希 c3407bb5 一致
- 检索/分组/尺寸/描边/暗亮主题/构造线/详情复制/导出 Sprite+JSON 全断言
- 参考截图相似度 1.0000

## 已知边界

见 README 的「已知边界」小节；不影响上述验收条款。
