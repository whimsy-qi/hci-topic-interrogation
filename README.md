# hci-topic-interrogation

> 对 HCI（人机交互）研究选题做「校准的建设性拷打」，并给出研究设计建议的 Agent Skill。
> An Agent Skill that stress-tests HCI research topics with a *calibrated, constructive* stance, then turns the survivors into rigorous research designs.

[中文](#中文) · [English](#english)

---

<a name="中文"></a>
# 中文

## 这是什么

一个面向 **HCI（人机交互）科研工作者**的 Agent Skill。它的核心不是"生成选题"，而是**拷打选题**：帮你判断一个 idea 的 novelty、找到最接近的已有工作、论证真实差异，然后把活下来的选题落成严谨的研究设计。

它遵循一条"校准哲学"——**默认保留并发展你的 idea，只在真正撞车时才诚实叫停**：

- 不追求"绝对原创"或"从未有人做过"的完美 idea；
- 不因为已有相似工作就过度防御性地否定一个方向；
- 也不为了保留 idea 而强行制造 novelty。

## 能力

### 1. 选题拷打（双臂结构）

- **臂 1 辩护者**：默认保留、发展你的 idea，深读最接近的文献，论证真实差异。
- **臂 2 裁判**：仅在「核心问题 + 关键方法 + 主要贡献」**三重高度重合**、无法实质区分时，才停止论证并明确指出撞车对象与重合点。

拷打四步：**默认保留 → 检索深读 → 差异论证 → 三重重合叫停**。产出为一份结构化《选题拷打报告》。

### 2. 研究设计

- **贡献类型先行**：先按 CHI 六类贡献（artifact / understanding users / methodology / theory / field deployment / meta-replication）归类，再判断"验证方式是否匹配"。
- **选题 → 方法匹配**：从"要回答什么问题"出发，匹配 HCI 方法族（实验 / 问卷 / 日记 / 案例 / 访谈 / 民族志 / 可用性测试 / 定性分析 / 自动化数据 / 测量 / 伦理）。
- **严谨性硬门槛**：HCI 红鲱鱼清单、效度威胁、统计-数据类型匹配、5 态收口（PASS / CONDITIONAL / FAIL / BLOCKED / NOT_ASSESSED）。

## 工具能力

| 工具 | 说明 |
|---|---|
| `scripts/search_hci.py` | 检索脚本：OpenAlex（主）+ DBLP（venue 校准），按 HCI 顶刊/顶会白名单过滤，输出结构化结果 + 证据边界。仅依赖 Python 3.8+ 标准库。 |
| `references/methods/` | 12 个原创方法 playbook（实验设计 / 统计分析 / 问卷 / 日记 / 案例 / 访谈 / 民族志 / 可用性测试 / 定性分析 / 自动化数据 / 测量 / 伦理）。 |
| `assets/topic-brief-template.md` | 拷打产出报告模板（novelty 论证 + 三重重合判定 + 研究设计）。 |
| 依赖宿主 agent 的 `web_search` / `web_fetch` | 深读论文全文（核心方法 / 问题设定 / 技术细节 / 贡献边界）。 |

## 借鉴的权威资料

本 skill 的方法学骨架与设计机制，调研并借鉴了以下开源 Agent Skill 仓库：

- [K-Dense-AI/scientific-agents](https://github.com/K-Dense-AI/scientific-agents)（human-computer-interaction-researcher）
- [WenyuChiou/ai-research-skills](https://github.com/WenyuChiou/ai-research-skills)（research-design-helper，Socratic 五段）
- [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)
- [richard-kim-79/archora-skills](https://github.com/richard-kim-79/archora-skills)
- [honghuy127/cs-ai-research-skills](https://github.com/honghuy127/cs-ai-research-skills)

领域知识与校验清单参考：

- **CHI 贡献类型分类**与 HCI 方法学（书目引用，非分发）：*Research Methods in Human-Computer Interaction*（2nd ed., Lazar / Feng / Hochheiser, Morgan Kaufmann / Elsevier, 2017）。
- **ACM SIGSOFT Empirical Standards**（开放获取校验清单）：https://acmsigsoft.github.io/EmpiricalStandards/
- 文献检索数据源：[OpenAlex](https://openalex.org)、[DBLP](https://dblp.org)。

> 本仓库**不含任何受版权保护的教材内容**，方法学内容均为原创表述；教材仅作书目引用。详见 `references/further-reading.md`。

## 如何安装使用

把本目录复制到你的 Agent Skills 目录：

- **Claude Code**：`.claude/skills/hci-topic-interrogation/`
- **DSH / 其他 Agent Skills 兼容工具**：项目内 `.agents/skills/hci-topic-interrogation/`，或全局 `~/.agents/skills/`

安装后，无需显式调用——当你提出/审视一个 HCI 选题时，它会根据 frontmatter 的触发场景自动加载。

## 安装后给 agent 的命令示例

**对话式（直接对 agent 说）：**

```
帮我拷打一下这个 HCI 选题：我想做一个基于眼动追踪的自适应阅读界面，判断它的 novelty 和可行性。
```

```
这个 idea 和已有工作到底差在哪？先帮我检索最接近的 HCI 顶刊论文，再逐条论证差异。
```

```
帮我把这个选题落成研究设计：该用什么方法、样本量大概多少、有哪些效度威胁要注意。
```

```
我担心这个方向和某篇 CHI 论文撞车了，帮我系统查一下，如果真撞车就明确指出重合在哪里。
```

**脚本式（直接跑检索）：**

```bash
python scripts/search_hci.py "gaze-based adaptive interface" --out result.md
python scripts/search_hci.py "cross-device interaction" --include-non-hci --json
```

> 使用前把 `scripts/search_hci.py` 顶部的 `MAILTO` 改成你的邮箱（OpenAlex 礼貌池要求）。

## License

MIT

---

<a name="english"></a>
# English

## What this is

An Agent Skill for **HCI (human-computer interaction) researchers**. Its job is not to *generate* topics, but to **stress-test** them: assess novelty, find the closest prior work, argue the real difference, then turn the surviving topic into a rigorous research design.

It follows a **calibration philosophy** — *preserve and develop your idea by default, and stop honestly only when it truly collides*:

- No pursuit of "absolutely original / never-done-before" ideas;
- No over-defensive rejection just because similar work exists;
- No fabricated novelty just to keep an idea alive.

## Capabilities

### 1. Topic interrogation (two-arm structure)

- **Arm 1 — Advocate**: preserve and develop your idea by default; deep-read the closest literature and argue the real difference.
- **Arm 2 — Referee**: only when the **core problem + key method + main contribution** all overlap irreconcilably does it stop and name the colliding works and where they overlap.

Four steps: **default-keep → search & deep-read → difference argument → triple-overlap stop**. Output is a structured *Topic Vetting Report*.

### 2. Research design

- **Contribution type first**: classify into CHI's six contribution types (artifact / understanding users / methodology / theory / field deployment / meta-replication), then check whether validation matches the type.
- **Topic → method matching**: choose HCI methods by the question being asked (experiment / survey / diary / case study / interview / ethnography / usability testing / qualitative analysis / automated data / measurement / ethics).
- **Rigor gates**: HCI red-herring list, validity threats, statistic–data-type matching, and a 5-state gate (PASS / CONDITIONAL / FAIL / BLOCKED / NOT_ASSESSED).

## Tooling

| Tool | Description |
|---|---|
| `scripts/search_hci.py` | Search script: OpenAlex (primary) + DBLP (venue calibration), filtered by an HCI venue whitelist, with structured output + evidence boundary. Python 3.8+ stdlib only. |
| `references/methods/` | 12 original method playbooks (experimental design / statistical analysis / surveys / diaries / case studies / interviews / ethnography / usability testing / qualitative analysis / automated data / measurement / ethics). |
| `assets/topic-brief-template.md` | Vetting report template (novelty argument + triple-overlap verdict + research design). |
| Relies on the host agent's `web_search` / `web_fetch` | Deep-reading full texts (core method / problem setting / technical details / contribution boundary). |

## Authoritative sources drawn on

The methodology skeleton and design mechanisms were informed by these open-source Agent Skill repositories:

- [K-Dense-AI/scientific-agents](https://github.com/K-Dense-AI/scientific-agents) (human-computer-interaction-researcher)
- [WenyuChiou/ai-research-skills](https://github.com/WenyuChiou/ai-research-skills) (research-design-helper, Socratic segments)
- [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)
- [richard-kim-79/archora-skills](https://github.com/richard-kim-79/archora-skills)
- [honghuy127/cs-ai-research-skills](https://github.com/honghuy127/cs-ai-research-skills)

Domain knowledge and checklists:

- **CHI contribution taxonomy** and HCI methodology (bibliographic reference only, not distributed): *Research Methods in Human-Computer Interaction* (2nd ed., Lazar / Feng / Hochheiser, Morgan Kaufmann / Elsevier, 2017).
- **ACM SIGSOFT Empirical Standards** (open-access checklists): https://acmsigsoft.github.io/EmpiricalStandards/
- Literature data sources: [OpenAlex](https://openalex.org), [DBLP](https://dblp.org).

> This repository contains **no copyrighted textbook content**; all methodology is original writing, and the textbook is cited only. See `references/further-reading.md`.

## Installation

Copy this directory into your Agent Skills directory:

- **Claude Code**: `.claude/skills/hci-topic-interrogation/`
- **DSH / other Agent Skills-compatible tools**: project-local `.agents/skills/hci-topic-interrogation/`, or global `~/.agents/skills/`

Once installed it auto-activates via the frontmatter trigger when you propose or examine an HCI topic.

## Example prompts after installation

**Conversational (say to the agent):**

```
Stress-test this HCI topic for me: a gaze-based adaptive reading interface. Judge its novelty and feasibility.
```

```
How is this idea actually different from prior work? Find the closest HCI papers and argue the difference one by one.
```

```
Turn my topic into a research design: what method, roughly what sample size, and what validity threats to watch for.
```

```
I'm worried this direction collides with a CHI paper. Search systematically, and if it truly collides, name exactly where they overlap.
```

**Script (run the search directly):**

```bash
python scripts/search_hci.py "gaze-based adaptive interface" --out result.md
python scripts/search_hci.py "cross-device interaction" --include-non-hci --json
```

> Before use, replace the `MAILTO` placeholder at the top of `scripts/search_hci.py` with your email (OpenAlex polite-pool requirement).

## License

MIT
