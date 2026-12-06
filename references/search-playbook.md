# 检索策略 + HCI venue 白名单

拷打四步第 2 步的「检索」。目标：精准找到最接近的一批论文，服务深读与差异分析——不是「搜一下有没有」。

## 优先用脚本

`scripts/search_hci.py` 调 OpenAlex（主）+ DBLP（venue 校准），按下面白名单过滤，输出结构化 JSON / Markdown。脚本只负责「找到 + 结构化」，不负责 novelty 判断。

## HCI venue 白名单

**会议**：CHI、UIST、CSCW、IMWUT/UbiComp、DIS、CHI PLAY、MobileHCI、ASSETS、IUI、GROUP、EICS。

**期刊**：TOCHI、IJHCS、Human–Computer Interaction、IJHCI、Interacting with Computers、PACM HCI。

（白名单是脚本里的常量，可自行扩展。）

## 检索纪律

1. **冻结证据边界**：每次检索记录「检索日期 / 库 / 查询词 / 筛选规则 / 停止条件」。结论只能说 "not located within the documented search boundary"，不许写 "没人做过"。
2. **多轮扩展**：先标题/关键词，再用相邻术语、citation chasing（追参考文献与被引）扩展；不要一轮就下"没找到"的结论。
3. **深读而非扫读**：对最接近的一批，读其核心方法/问题设定/技术细节/贡献边界——禁止只凭标题、摘要、表面相似判断。
4. **结构化落盘**：结果存成 search-results，字段含 标题/作者/venue/年份/引用数/DOI/摘要/OA 链接/表面相关度，供 novelty-argument 引用溯源。

## 何时算够

- 至少覆盖：a) 直接同名/近义方向；b) 相邻术语与上位概念；c) 被引与引用图里反复出现的关键论文。
- 能回答「最接近的 3–5 篇是谁、各自贡献边界在哪」时，进入第 3 步差异分析。
