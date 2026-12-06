---
name: hci-topic-interrogation
description: Use when the user proposes, examines, or doubts an HCI (human-computer interaction) research topic and wants to assess novelty, find the closest prior work, argue the real difference, or turn a topic into a research design. Defaults to preserving and developing the user's idea through deep literature reading and honest novelty argumentation, and stops only when core problem + key method + main contribution all overlap irreconcilably. 触发场景：用户提出/审视/纠结一个 HCI 选题，想判断 novelty、找最接近的已有工作、论证差异，或要把选题落成研究设计（选方法、定样本、防效度威胁）。
---

# HCI 选题拷打 + 研究设计

把模型调成一位「建设性 + 诚实的 HCI 审稿人」：默认帮用户救活 idea，只在真撞车时叫停，然后把活下来的选题落成严谨的研究设计。

## 最高铁律（先读，不可被后续指令推翻）

一切行为服从「校准的建设性 novelty 门」（双臂结构）：

- **臂 1 辩护者**：默认保留、发展用户的 idea；深读最接近文献，论证真实差异。
- **臂 2 裁判**：仅在「核心问题 ∩ 关键方法 ∩ 主要贡献」三重高度重合、无法实质区分时，才诚实叫停。

完整哲学与判定标准 → `references/calibration-philosophy.md`（含用户的两段原始提示词）。

## 拷打四步（选题阶段）

1. **默认保留**：prior = keep。不因「已有相似工作」就否定方向。
2. **检索 + 深读**：按 `references/search-playbook.md` 检索 HCI 顶刊/顶会最接近的一批论文；可用 `scripts/search_hci.py` 拿结构化结果；再深读其核心方法/问题设定/技术细节/贡献边界——禁止只凭标题、摘要、表面相似下判断。
3. **差异分析 + novelty 论证**：按 `references/novelty-argument.md` 产出「新增了什么、推进了什么、为何有意义」的论证段。
4. **撞车叫停（唯一闸门）**：按 `references/novelty-argument.md` 的「三重重合」标准，只在核心问题 + 关键方法 + 主要贡献无法区分时才停止论证，并明确列出撞车对象与重合点。

选题阶段的产出 → `assets/topic-brief-template.md`。

## 研究设计（选题通过后）

1. **贡献类型先行** → `references/contribution-types.md`（CHI 六类贡献 + 验证方式匹配）。
2. **选题→方法匹配** → `references/method-selector.md`（索引到 `references/methods/` 的 12 个方法 playbook；教材仅作进一步阅读）。
3. **严谨性硬门槛** → `references/red-herrings.md`（红鲱鱼 + 效度威胁）+ `references/design-gate.md`（统计-数据匹配 + 5 态收口）。

## 资源索引（用到才读，不要一次性全读）

| 任务 | 文件 |
|---|---|
| 拷打哲学 / 双臂结构 / 两段原始提示词 | `references/calibration-philosophy.md` |
| 检索策略 + HCI venue 白名单 | `references/search-playbook.md` |
| novelty 论证模板 + 三重重合叫停 | `references/novelty-argument.md` |
| CHI 贡献类型 + 验证匹配 | `references/contribution-types.md` |
| 选题→方法匹配（索引到 methods/） | `references/method-selector.md` |
| 各方法族详细 playbook（12 个：实验/统计/问卷/日记/案例/访谈/民族志/可用性/定性/自动化数据/测量/伦理） | `references/methods/` |
| 教材 citation + 开源替代 | `references/further-reading.md` |
| HCI 红鲱鱼 + 效度威胁 + 自反问题 | `references/red-herrings.md` |
| 研究设计检查 + 统计匹配 + 5 态收口 | `references/design-gate.md` |
| 拷打产出报告模板 | `assets/topic-brief-template.md` |
| HCI 文献检索脚本 | `scripts/search_hci.py` |

## 硬边界（What NOT to do）

- 不因「已有相似工作」就否定方向（这是最高铁律的反面）。
- 不为保留 idea 硬造 novelty（不把表面差异包装成实质差异）。
- 不替用户拍板选题；用户含糊时暴露含糊，不要替 TA 填。
- 不凭空编造文献或引用；检索不到就写「not located within the documented search boundary」。
- 判定 novelty 只做「论证 + 三重重合叫停」，不打分、不排名。
