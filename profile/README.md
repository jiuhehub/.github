![云南久核算力 · 工程与能源智能体 · AI agents for infrastructure and energy](/profile/assets/jiuhe-engineering.webp)

我们为新能源和水利工程团队开发 AI 智能体，帮助工程师查阅原始资料、核对工程量、跟进现场任务。  
We build AI agents for renewable energy operations and civil engineering.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/profile/assets/yunshu-dark.svg">
  <img src="/profile/assets/yunshu.svg" alt="01 云枢 · 云南新能源智慧工作台" width="100%">
</picture>

### 风场发电进度落后，先查什么？

在云枢里，先对照发电计划完成率和设备可用率，再查同期检修记录。会后，团队可以跟踪每项任务的负责人、期限和办理进度。

[打开云枢 ↗](https://jiuhehub.com/) · [场景说明](/profile/yunshu/README.md)　演示需登录

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="/profile/assets/channel-dark.svg">
  <img src="/profile/assets/channel.svg" alt="02 材料核销 · 从断面图到用量复核，示意水渠全长 25 米，签认 20 米" width="100%">
</picture>

### 440 公斤水泥，差在哪一笔？

在这个模拟算例中，水渠全长 25 米，本期签认了 20 米。按签认量计算，水泥应耗 12,480 kg。班组盘点后倒算出实耗 12,920 kg。工程师还需要核对班组间的调拨单。

<details>
<summary>展开复算过程 · 模拟数据</summary>

| 核对项 | 计算过程 | 结果 |
| --- | --- | ---: |
| 签认方量 | 1.92 m² × 20 m | 38.40 m³ |
| 水泥应耗 | 38.40 m³ × 325 kg/m³ | 12,480 kg |
| 水泥实耗 | 期初 1,200 + 领用 14,000 − 退库 500 − 期末 1,780 | 12,920 kg |
| 待核差额 | 实耗 − 应耗 | +440 kg |

缺少期末盘点，实耗暂时留空。若找到双方已签认的 440 kg 调出记录，班组实耗随之调整，仓库无需再次扣减库存。

</details>

[完整算例](/profile/material-check/README.md) · [Python 源码](/profile/material-check/reconcile.py) · [测试](/profile/material-check/test_reconcile.py)

### 智能体工程实践 · Engineering notes

- **资料问答**　检索前先核对阅读权限。答复附文件版本和原页，遇到相互矛盾的条款时列出两处依据。
- **方案审查**　对照施工图与变更记录标出需要复核的引用，保留原句和修改建议，由工程师签认。
- **工具调用**　调度器已接收任务，回执却丢了。智能体如何避免重复提交？ [本地模拟](/profile/retry-traces/README.zh-CN.md) · [Retry Traces](/profile/retry-traces/README.md)
