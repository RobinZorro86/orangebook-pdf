# V1→V2 橙皮书增量更新模式

> 2026-05-30 实战记录：珍珠宝石Shopify独立站橙皮书 V1.0→V2.0

## 模式总结

当已有橙皮书 V1 需要深化内容时，不走完整项目流程（Kanban swarm 从零开始），而是走**增量更新**：

```
分析薄弱章节 → 3-5路并行搜索 → 新资料入库 → 整合到V1 MD → 重渲染V2 PDF → git push
```

## 实战数据（珍珠宝石Shopify独立站）

| 指标 | V1 | V2 | 增量 |
|------|-----|-----|------|
| 正文大小 | 18.5KB | 26.5KB | +43% |
| PDF页数 | 16页 | 22页 | +37.5% |
| 章节数 | 8章+4附录 | 9章+5附录 | +1章+1附录 |
| 研究资料 | 3份 | 4份 | +1份 |
| 搜索来源 | 17+12条 | 50+条 | 显著增加 |

## 并行搜索分工

本次使用了5路并行 Agent，但因 delegate_task 限制实际跑3路：

| Worker | 聚焦方向 | 主要工具 | 返回质量 |
|--------|---------|---------|---------|
| Worker 1 | 珍珠市场数据+日本品牌定位 | mcp_MiniMax + web_search | 高（Akoya分级、产地数据） |
| Worker 2 | Shopify建站深化+BASE平台运营 | web_search + mcp_MiniMax | 高（BASE费率、KOMOJU支付） |
| Worker 3 | SEO/GEO深化+Schema实操 | web_search + mcp_MiniMax | 中高（JSON-LD代码、GEO数据） |

**经验**：3路并行 Agent 已经能覆盖主要深化需求。剩余2路（广告投流+对标案例）的数据在V1已有基础，直接由主Agent用 web_search 补充即可。

## V2 新增内容清单

1. **第1章** — Akoya珍珠完整分级体系表格、日本产地分布数据、2018年全国产额、"Made in Japan" 3-5倍溢价
2. **第3章（全新）** — Shopify vs BASE.jp对比表、BASE费用陷阱分析、双平台策略、STORES/makeshop/EC-CUBE对比、KOMOJU日本支付配置
3. **第4章** — GEO完整定义（62% AI曝光率+2.3x转化）、Product Schema JSON-LD代码示例、Google Shopping Feed优化、Core Web Vitals指标、多语言SEO优先级、Moonglow多货币数据
4. **第7章** — Mikimoto 2024杨紫琼代言、Tasaki方源资本收购、STAR JEWELRY/WSP案例、定位对比
5. **第9章** — 3个新避坑（BASE费率、日文翻译、Core Web Vitals）
6. **附录D（全新）** — 日本独立站平台完整对比表
7. **附录C** — 新增3-5倍品牌溢价定价策略

## 渲染参数变化

```bash
# V1
--badges "素材来源:4方向并行搜索+29条来源,..."
--toc "第一章=...,第八章=实战路线图"
--toc-appendix "A=术语速查表,B=图片尺寸,C=定价策略,D=参考来源"

# V2
--badges "素材来源:5方向并行搜索+50+来源,..."
--toc "第一章=...,第三章=Shopify vs BASE平台选择,...,第九章=关键指标与常见坑"
--toc-appendix "A=...,D=日本独立站平台对比,E=推荐阅读与参考来源"
```

关键：V2 增加了第3章和第9章（V1的第8章变为V2的第9章），附录从D增到E。

## 搜索质量经验

- **SearXNG 英文搜索效果最好**：Akoya pearl、Shopify vs BASE、jewelry SEO 等英文关键词
- **SearXNG 对 CJK 查询噪声大**：搜索"珍珠市场分析"返回大量日文本地页面
- **MiniMax 中文搜索补充效果好**：覆盖 SearXNG 弱的中文源
- **x_search 子 Agent 不可用**：delegate_task 的 toolset 不含 x_search，主 Agent 可直接用
- **web_extract 深度提取成功率约70%**：部分付费报告/日文站点返回截断内容