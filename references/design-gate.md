# 研究设计检查 + 5 态收口

选题通过拷打后，用它把研究设计收口。原则：不打分、不排名，只落到可执行状态。

## 收口状态（5 态）

- **PASS**：每个必检项都有充分证据支撑。
- **CONDITIONAL**：无已知致命缺陷，但有界缺陷/显式假设/已接受风险（带 owner + 解决条件）。
- **FAIL**：一个或多个必检项不满足 → 需改设计 / 收窄 / 放弃。
- **BLOCKED**：缺 access / 审批 / 资源 / 依赖，无法判定。
- **NOT_ASSESSED**：还没查这个 gate → 不做质量声明。

**优先规则**：证据证明有缺陷用 FAIL，依赖缺失才用 BLOCKED；不要因为 deadline 临近把 FAIL 改成 CONDITIONAL；不要假设审批存在就把 BLOCKED 改成 PASS。

## 必检项（研究设计）

1. **贡献类型与验证方式匹配**（见 contribution-types.md）。
2. **人群/情境/任务界定清楚，范围声明诚实**。
3. **样本量有理据**：每条件 N + 功效分析（α=0.05，power 0.80，效应量用 Cohen 惯例 small .2 / medium .5 / large .8）；HCI 实验常 12–24/条件（between）或 12–20（within），要 justify，不默认 n=10。
4. **实验单元正确**：按 participant（CSCW 按 dyad/team）随机化与分析，不把 trial 当 subject（伪重复）。
5. **对照与反事实**：concurrent control + 合适的 baseline；负对照必须是"真负对照"。
6. **测量与分析匹配**（见 red-herrings.md 的统计-数据匹配表）。
7. **效度威胁被处理或收界**（demand、novelty、selection、reactivity）。
8. **伦理/consent/报酬/数据治理已覆盖**（见教材 Ch15）。
9. **可复现**：材料与代码尽量上 OSF/Zenodo；confirmatory 分析预注册。
10. **claims 校准到证据强度**：lab n=12 不等于 "people prefer"。

## 最便宜决定性一步

对每个设计，找出「最便宜的决定性证伪」：那个一旦失败整个选题就垮的假设，先花最小成本验证它。硬假设失败就停/pivot，不要堆积装饰性工作。

## 方法适配（等价负担原则）

- survey → 查工具效度 / 响应偏差 / 缺失。
- qualitative → 查 sampling rationale / reflexivity / coding trace / saturation；**不套 p 值门槛**。
- controlled experiment → 查随机化 / 对照 / 功效 / 效度威胁。
- 不给质性工作强加定量 checklist；也不给定量工作删掉本应适用的门槛。
