<p>
<picture>
  <source media="(max-width: 680px) and (prefers-color-scheme: dark)" srcset="/profile/assets/jiuhe-engineering-narrow-dark.webp">
  <source media="(max-width: 680px)" srcset="/profile/assets/jiuhe-engineering-narrow.webp">
  <source media="(prefers-color-scheme: dark)" srcset="/profile/assets/jiuhe-engineering-dark.webp">
  <img src="/profile/assets/jiuhe-engineering.webp" alt="云南久核算力 · 工程与能源智能体。背景为丽江石鼓一带的地形浮雕。" width="100%">
</picture>
</p>

久核算力为新能源场站和水利工程团队开发智能体，主要工作包括工程资料检索、施工方案审查和材料核销。  
We build AI agents for renewable energy operations and civil engineering.

## 云枢

运营人员在云枢里查看场站发电量和工程进度，对照检修记录分析发电偏差，跟进周会上分派的任务。

<p>
<picture>
  <source media="(max-width: 680px) and (prefers-color-scheme: dark)" srcset="/profile/assets/yunshu-narrow-dark.svg">
  <source media="(max-width: 680px)" srcset="/profile/assets/yunshu-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="/profile/assets/yunshu-dark.svg">
  <img src="/profile/assets/yunshu.svg" alt="云枢周报模拟数据。计划 4,200 MWh，实际 3,864 MWh，完成率 92%。周三发电量最低，为 408 MWh。" width="100%">
</picture>
</p>

[打开云枢](https://jiuhehub.com/)（需登录） · [风场周报示例](/profile/yunshu/README.md)

## 材料核销

工程人员按当期签认的工程量计算材料应耗，物资人员根据收发单和两次盘点倒算实耗。两边的数字有出入时，再查班组间的调拨记录。

<p>
<picture>
  <source media="(max-width: 680px) and (prefers-color-scheme: dark)" srcset="/profile/assets/channel-narrow-dark.svg">
  <source media="(max-width: 680px)" srcset="/profile/assets/channel-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="/profile/assets/channel-dark.svg">
  <img src="/profile/assets/channel.svg" alt="水渠模拟算例。图纸全长 25 米，签认 20 米。水泥应耗 12,480 kg，实耗 12,920 kg，待核差额 440 kg。" width="100%">
</picture>
</p>

<details>
<summary>水渠算例 · 展开 440 公斤差额的计算过程</summary>

水渠全长 25 米，当期签认 20 米。按本例的断面尺寸和水泥用量系数计算。

| 核对项 | 计算过程 | 结果 |
| --- | --- | ---: |
| 签认方量 | 1.92 m² × 20 m | 38.40 m³ |
| 水泥应耗 | 38.40 m³ × 325 kg/m³ | 12,480 kg |
| 水泥实耗 | 期初 1,200 + 领用 14,000 − 退库 500 − 期末 1,780 | 12,920 kg |
| 待核差额 | 实耗 − 应耗 | +440 kg |

如果两支班组签认的调拨单能证实其中 440 公斤已经调出，原班组的实耗就改为 12,480 公斤。仓库发料量保持不变。缺少凭据时，差额保留待核。

</details>

[完整算例](/profile/material-check/README.md) · [Python 源码](/profile/material-check/reconcile.py) · [测试](/profile/material-check/test_reconcile.py)

## 工程笔记

**资料检索**　智能体按岗位权限检索文件，引用时标明版本和页码。两份文件的规定有出入时，答复同时列出两处原文，供工程师核对。

**方案审查**　工程师对照施工图和设计变更，逐条审阅智能体标出的引用和修改建议。原文与修订记录一并保留。

**任务重试**　调度器收到任务后，回执可能在传输途中丢失。调度器可根据原请求编号识别重试，避免重复创建任务。 [中文](/profile/retry-traces/README.zh-CN.md) · [English](/profile/retry-traces/README.md)

---

<sub>封面地形取自云南丽江石鼓一带 · <a href="/profile/assets/terrain.md">USGS / Mapzen</a></sub>
