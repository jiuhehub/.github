<picture>
  <source media="(max-width: 680px)" srcset="/profile/assets/cad-hero-mobile.webp">
  <img src="/profile/assets/cad-hero.webp" width="100%" alt="JiuheHub · AI for Physical Engineering. Cutaway of four generating units.">
</picture>

[简体中文](https://github.com/jiuhehub/.github/blob/main/profile/README.zh-CN.md) · [Yunshu](https://jiuhehub.com/) · [research@jiuhehub.com](mailto:research@jiuhehub.com)

We build AI agents for energy and infrastructure engineering. Our work spans hydropower design, renewable energy simulation and software performance.

## A four-unit underground powerhouse

Four generating units and their waterways share a single assembly. We check shaft spacing, pipe sections, component positions and equipment clearances.

<picture>
  <source media="(max-width: 680px) and (prefers-color-scheme: dark)" srcset="/profile/assets/cad-plant-mobile-dark.webp">
  <source media="(max-width: 680px)" srcset="/profile/assets/cad-plant-mobile.webp">
  <source media="(prefers-color-scheme: dark)" srcset="/profile/assets/cad-plant-dark.webp">
  <img src="/profile/assets/cad-plant.webp" width="100%" alt="The powerhouse model contains 491 solids in 367 component instances. The reference model passed 368 geometric checks.">
</picture>

## Faster wind, solar and storage simulations

We tested **4,096 combinations of wind, solar and battery capacity** in Yunshu’s dispatch engine using a synthetic year of generation and demand. We computed configurations in parallel while keeping all 8,760 hours in sequence for each one.

<picture>
  <source media="(max-width: 680px)" srcset="/profile/assets/energy-mobile.webp">
  <img src="/profile/assets/energy.webp" width="100%" alt="Single-core CPU benchmark on synthetic data. The median time per batch fell from 947.3 to 95.4 ms, a 9.9× speedup. The surface shows simulated wind and solar output.">
</picture>

All **35,880,960 hourly battery states** matched the baseline exactly.

<details>
<summary>Inspect the CPU benchmark, the month-boundary test and all 24 timing pairs</summary>

**Scope** · Single-site batch simulation with synthetic generation and load profiles. The surface shows how simulated wind and solar output varies by hour and season for one configuration.

**Implementation** · The baseline uses NumPy batch operations. A C++ prototype uses AVX2 to process several configurations at once. Both versions use double precision, carry charge forward hour by hour and share the same reporting logic.

**Timing** · Both versions ran on the same logical core of an AMD Ryzen 7 6800H. After two warm-ups each, we alternated execution order across 12 pairs. The figure shows the first run, with median batch time falling from 947.3 ms to 95.4 ms. After a clean rebuild, a second set of 12 pairs measured 1,104.1 ms and 114.5 ms, a **9.6× speedup**. These timings apply only to this synthetic workload.

**Negative control** · We deliberately reset each month to the initial charge for January. Annual grid purchases changed in all 3,840 configurations with batteries. The other 256 had no storage.

**Verification** · Outside the timed runs, we compared hourly battery states, monthly and annual totals, and energy balances for generation, demand and storage. We also tested 10 additional conditions, including full and empty batteries and blocked exports.

[Raw timings and verification results · JSON](https://github.com/jiuhehub/.github/blob/main/profile/benchmarks/dispatch.json)

</details>

## Parallelizing across months

The energy left in a battery at the end of January determines how much it can deliver in February. We plan to give a coding agent several days to simulate months in parallel while preserving the charge carried across month boundaries. We will replay each revision on unseen load profiles and record runtime, the first hour of any divergence and each intervention by an engineer.

---

**[Yunshu](https://jiuhehub.com/)** is our platform for renewable energy operations and project management. Sign-in required.  
**Research collaboration** · [research@jiuhehub.com](mailto:research@jiuhehub.com)
