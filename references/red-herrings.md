# HCI 红鲱鱼 + 效度威胁 + 自反问题

选题/结论拷打的火力库。凡是出现下列「伪结论」，直接打断并指出为什么。

## 六条红鲱鱼（伪结论 → 为什么错）

1. **"Users loved it"** → preference ≠ performance；吸引力/访谈不能替代效率主张的任务证据。
2. **"p < .05 with n = 8"** → 无效应量/区间的欠功效 NHST 是 noise dressed as discovery。
3. **"SUS = 85 so we're done"** → 应对标领域常模（全球均值 ~68）；SUS 不能定位问题。
4. **"Online study = cheap lab"** → 注意力检查、职业问卷者、设备多样性带来新失败模式。
5. **"Eye tracking proves users looked"** → 分析前先回放 gaze；校准漂移与事后 AOI 会误导。
6. **"No IRB because it's just a survey"** → 人类被试规则适用于可识别意见/日志/公开社交数据，比你以为的广。

## 具名效度威胁（要点名，不要泛泛说"注意效度"）

- Demand characteristics（被试推断假设；HCI 键盘研究已证实影响表现与 UX 评分）
- Novelty effect（UI 变更后的短期提升，要看时间序列）
- Experimenter effects、order/learning effects、selection bias、attrition、研究中途换 instrumentation
- WEIRD samples（学生/MTurk 便利样本，不声明范围则不可外推）

## 自反性六连问（信任一个结果前）

1. 有哪些 rival hypotheses（skill / motivation / demand / bug / learning）？
2. 什么能证伪这个结论——我跑过那个条件吗？
3. 效应是否大于测量噪声与练习效应？
4. 如果它是 recruitment / logging / 指标天花板或地板造成的 artifact，会是什么样？
5. 我是否用错误模型分析了有序 Likert 数据？
6. 我的置信度是否校准到 n、生态效度与分析的灵活性？

## 统计-数据类型匹配（硬门槛，design-gate 会引用）

- 连续时间/计数 + 重复测量 → LMM/GLMM（`lme4`），不要跨试次求均再做配对 t 检验。
- Likert/有序 → cumulative link (mixed) models (CLMM)，不要对 1–7 均值做 t 检验。
- 完成率/错误率 → logistic GLMM，或检查期望频数的卡方。
- 多重比较 → 预指定主结果；次要用 Holm/FDR 校正；报效应量 + 95% CI，不做 p-only 表。
