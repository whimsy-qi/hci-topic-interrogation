# 选题 → 方法匹配

选好贡献类型后，按「要回答什么问题」匹配方法。每种方法的详细 playbook 见 `references/methods/`；本文件只做选型决策与索引。

## 方法选型决策（先回答三问）

1. 是生成性（探索问题）还是评估性（验证假设）？
2. 是态度性（人怎么说）还是行为性（人怎么做）？
3. 是质性、定量还是混合？

## 方法 playbook 索引

| 需求 | playbook |
|---|---|
| 受控实验 / 因果验证 | `methods/experimental-design.md` |
| 定量结果分析 | `methods/statistical-analysis.md` |
| 大范围态度/意见 | `methods/surveys.md` |
| 长时程自我报告 | `methods/diaries.md` |
| 深度单例/情境 | `methods/case-studies.md` |
| 访谈与焦点小组 | `methods/interviews-focus-groups.md` |
| 田野/真实实践 | `methods/ethnography.md` |
| 可用性测试 | `methods/usability-testing.md` |
| 定性数据分析 | `methods/qualitative-analysis.md` |
| 日志/在线/普适数据 | `methods/automated-ubiquitous-data.md` |
| 体验/绩效测量 | `methods/measurement.md` |
| 伦理与人类被试 | `methods/ethics-participants.md` |

## 常见选题 → 方法映射

- 「新交互技术更好用」→ Artifact + 可用性测试（`usability-testing.md`）或受控实验（`experimental-design.md`）。
- 「理解某类用户/情境」→ 访谈/焦点（`interviews-focus-groups.md`）、民族志（`ethnography.md`）、日记（`diaries.md`）。
- 「大范围态度/习惯」→ 问卷（`surveys.md`）。
- 「真实环境长期行为」→ 部署 + 自动化数据（`automated-ubiquitous-data.md`）。
- 质性发现 → 用 `qualitative-analysis.md` 的编码与主题分析。

## 注意

- 方法选型从「要学什么」出发，不从「我熟悉什么方法」出发。
- 需要方法细则时，读 `references/methods/` 下对应 playbook，不要凭记忆。

## 进一步阅读（教材，仅作进阶引用，不随 skill 分发）

本 skill 的方法学内容均为**原创表述**；下面的教材章节名只是事实性阅读指引（列出章节名不构成侵权），拥有该书的用户可按章节查证：

- 《Research Methods in Human-Computer Interaction》(2nd ed., Lazar / Feng / Hochheiser, Morgan Kaufmann / Elsevier, 2017) 第 2–16 章。
- 开源替代见 `further-reading.md`。
