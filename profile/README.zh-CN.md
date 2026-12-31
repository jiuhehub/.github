<picture>
  <source media="(max-width: 680px)" srcset="/profile/assets/cad-hero-zh-mobile.webp">
  <img src="/profile/assets/cad-hero-zh.webp" width="100%" alt="久核算力 · 面向工程设计的人工智能。四台水轮发电机组的剖视图。">
</picture>

[English](https://github.com/jiuhehub) · [云枢](https://jiuhehub.com/) · [research@jiuhehub.com](mailto:research@jiuhehub.com)

久核算力为能源与基础设施工程开发 AI 智能体。我们的工作涵盖水电工程设计、可再生能源仿真和计算性能优化。

## 四机组地下厂房

四台发电机组与输水系统共用一个厂房模型。我们逐一核对机组轴距、管道截面、构件位置和设备净空。

<picture>
  <source media="(max-width: 680px) and (prefers-color-scheme: dark)" srcset="/profile/assets/cad-plant-zh-mobile-dark.webp">
  <source media="(max-width: 680px)" srcset="/profile/assets/cad-plant-zh-mobile.webp">
  <source media="(prefers-color-scheme: dark)" srcset="/profile/assets/cad-plant-zh-dark.webp">
  <img src="/profile/assets/cad-plant-zh.webp" width="100%" alt="地下厂房基准模型包含 491 个几何实体、367 个构件实例，通过 368 项几何检查。">
</picture>

## 风光储调度仿真加速

我们用一年的合成数据，在云枢调度引擎上测试了 **4,096 组风电、光伏和储能配置**。每组按顺序模拟 8,760 小时，不同配置并行计算。

<picture>
  <source media="(max-width: 680px)" srcset="/profile/assets/energy-zh-mobile.webp">
  <img src="/profile/assets/energy-zh.webp" width="100%" alt="合成数据单核 CPU 基准测试。整批耗时中位数从 947.3 毫秒降至 95.4 毫秒，加速 9.9 倍。曲面为风光模拟出力。">
</picture>

**35,880,960 个逐时储能状态**均与原版一致。

<details>
<summary>查看单核测试方法、跨月反例和原始计时</summary>

**测试范围**　单站批量调度。使用合成的风光出力和用电负荷，图中曲面展示一组方案的风光出力随时刻和季节的变化。

**优化方法**　基线是现有的 NumPy 批量实现。实验版用 C++ 和 AVX2 向量指令同时计算多组配置，保留双精度运算、逐时电量传递和原有汇总逻辑。

**计时**　两版固定在 AMD Ryzen 7 6800H 的同一逻辑核心上，各预热两轮后交替运行 12 轮。上图为首次测试，整批耗时中位数从 947.3 毫秒降到 95.4 毫秒。重新构建后再测 12 轮，耗时从 1,104.1 毫秒降至 114.5 毫秒，加速 **9.6 倍**。结果仅适用于本次单站合成测试。

**反例**　我们故意把每个月的期初电量重置为年初值。3,840 组配有储能的方案全部出现全年购电量偏差，其余 256 组未配置储能。

**复核**　在计时之外逐小时比对电池电量，并单独核验月度和年度汇总、发电侧平衡、用电侧平衡与储能电量平衡。另测了满电、空电、禁止上网等 10 种边界条件。

[两次测试的 24 轮原始计时与核验结果 · JSON](https://github.com/jiuhehub/.github/blob/main/profile/benchmarks/dispatch.json)

</details>

## 跨月并行计算

一月末的电池余量决定了二月初能放多少电。我们计划让编程智能体用几天时间改写求解器，在保留月末电量的同时并行计算不同月份。每次改动后，我们会用未见过的负荷曲线复测，记录耗时、首次出现偏差的时刻和工程师介入次数。

---

**[云枢](https://jiuhehub.com/)** 是久核算力的新能源运营与工程管理平台，需登录使用。  
**研究合作** · [research@jiuhehub.com](mailto:research@jiuhehub.com)
