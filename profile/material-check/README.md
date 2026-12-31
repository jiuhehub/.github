# 25 米水渠的材料复核

[计算脚本](reconcile.py) · [测试](test_reconcile.py) · [返回久核算力](https://github.com/jiuhehub)

本例按同一段水渠的施工记录，分别计算图纸工程量、当期签认量和班组水泥实耗。尺寸、配比和收发记录均为模拟数据。

<p>
<picture>
  <source media="(max-width: 680px) and (prefers-color-scheme: dark)" srcset="../assets/channel-narrow-dark.svg">
  <source media="(max-width: 680px)" srcset="../assets/channel-narrow.svg">
  <source media="(prefers-color-scheme: dark)" srcset="../assets/channel-dark.svg">
  <img src="../assets/channel.svg" alt="水渠横断面与签认范围示意。水渠全长 25 米，斜线标出已签认的 20 米。" width="100%">
</picture>
</p>

## 图纸量与签认量

算例中的水渠外宽 3.00 m，外高 2.00 m，底板和两面侧墙都厚 0.30 m。内空宽 2.40 m，高 1.70 m。忽略端头、接缝和其他构造。

| 计算项 | 本例采用的依据 | 结果 |
| --- | --- | ---: |
| 混凝土断面面积 | 3.00 × 2.00 − 2.40 × 1.70 | 1.92 m² |
| 图纸全量 | 断面面积 × 25 m | 48.00 m³ |
| 当期签认量 | 断面面积 × 20 m | 38.40 m³ |
| 本期水泥应耗 | 签认量 × 本例用量系数 325 kg/m³ | 12,480 kg |

若误用全长，水泥应耗就会多算 3,120 kg。剩余 5 米的工程量要等后续签认再计入。

## 班组收发与盘点

| 项目 | 水泥数量 |
| --- | ---: |
| 期初盘点 | 1,200 kg |
| 仓库发给本班组 | 14,000 kg |
| 班组退库 | 500 kg |
| 期末盘点 | 1,780 kg |

本月净领 13,500 kg。根据两次盘点，倒算的实际耗用为 1,200 + 13,500 − 1,780 = **12,920 kg**。这比应耗多 440 kg，需要查明去向。单凭差额无法判断损耗、责任或扣款。

## 本地复算

把两个 Python 文件放进同一目录，用 Python 3.9 或更高版本运行。无需联网或安装依赖。

```sh
python3 reconcile.py
python3 reconcile.py --case missing-count
python3 reconcile.py --case transfer
python3 -m unittest -v
```

| 情形 | 结果 | 后续动作 |
| --- | --- | --- |
| 首次核算 | `REVIEW` | 差额 +440 kg，核对盘点和调拨记录。 |
| 缺少期末盘点 | `COUNT_REQUIRED` | 保留净领数量，实耗和差额暂时留空。 |
| 另有 440 kg 调出记录，且双方已签认 | `MATCH` | 本班组实耗改为 12,480 kg，仓库发料量不变。 |

第三行假设找到了独立凭据。程序不会根据差额自动生成调拨记录。本例只处理一个班组、一个期间和一种材料，不含实际工程设计参数或客户数据。

### English summary

The drawing covers 25 m of channel. Only 20 m have been signed off for this period. A stock balance gives 12,920 kg of cement used against an allowance of 12,480 kg. The 440 kg difference calls for review. A missing closing count leaves consumption unknown. An independently confirmed transfer changes the crew balance without changing warehouse issues.
