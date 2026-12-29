# Multi-commodity pickup and delivery routing with equitable allocation

> ## Current data: [benchmark-v2](benchmark-v2/)
>
> The current release contains **68 distinct instances on 25 networks** and **820 groups of fixed routes**. The population weights of the demand nodes and the candidate sites of the counties in the United States have been corrected. The folder holds input data only, results on these instances are not included yet.
>
> [Description](benchmark-v2/README.md) · [Instances](benchmark-v2/instances.zip) · [Index](benchmark-v2/instances.csv) · [Fixed routes](benchmark-v2/routes.jsonl) · [Checksums](benchmark-v2/SHA256SUMS)
>
> **The earlier 82 instances and their results in the root folder and in `results/` are kept for the record only. Do not combine them with the current data**, even where instance names look alike.
>
> ## 当前数据：[benchmark-v2](benchmark-v2/)
>
> 当前版本包含**68个不同算例、25个配送网络和820组固定路线**，已修正需求点的人口权重和美国县域的候选站点。该目录只包含输入数据，暂不包含这些算例的计算结果。
>
> [说明](benchmark-v2/README.md) · [算例](benchmark-v2/instances.zip) · [索引](benchmark-v2/instances.csv) · [固定路线](benchmark-v2/routes.jsonl) · [校验值](benchmark-v2/SHA256SUMS)
>
> **根目录和 `results/` 中的旧版82个算例及其结果仅用于历史追溯，不能与新版数据混用**，算例名称相近时也是如此。

---

**Everything below describes the earlier release of 82 instances. 以下内容均为旧版82个算例的说明。**

Instances and results of the paper

> 考虑公平分配的多商品取送货路径优化
> (*Multi-commodity pickup and delivery routing with equitable allocation*)

[中文说明](#中文说明)

## Problem

Identical vehicles leave a depot, collect several commodities at pickup nodes and distribute them to demand nodes. Supply is far below need, so not every node has to be visited. The routes, the quantities picked up and the quantities delivered are decided together. The objective is the weighted quantity delivered minus the population-weighted differences in quantity per person between demand nodes, equation (2) of the paper.

## Instances

The set contains 82 instances on 40 networks: food banks in the United States and Israel, food distribution in Shanghai and Beijing, relief distribution after the 1999 Chi-Chi and the 2008 Wenchuan earthquakes, and relief supplies and evacuation shelters of Hualien County and New Taipei City (Taiwan, China). They have 9 to 372 pickup and demand nodes, 2 or 4 commodities and 1 to 39 vehicles. The origin of the data and the conversions are described in [SOURCES.md](SOURCES.md).

An instance name consists of the network, the number of vehicles `K` and the route limit `T` in minutes, for example `sandiego_K39_T480`. The file `instances.csv` lists the main data of all instances.

The 14 instances of Hualien County and New Taipei City are `hualien1` to `hualien5`, `newtaipei1` and `newtaipei2`. Instances, solutions and results were last updated on 26 December 2026.

## Files

| Path | Content | In the paper |
|---|---|---|
| `instances.csv` | main data of all instances | Tables 3 and C2 |
| `instances.zip` | instance files | |
| `sensitivity_instances.zip` | two networks with other numbers of vehicles and route limits | Figure 9 |
| `solutions.zip` | best solution found by ALNS-PDLP for every instance | |
| `results/cplex_full_model.csv` | complete model solved by CPLEX 22.1, at most 3600 s. The column `start` tells whether an initial plan was given. The gaps in the paper use the smaller of `upper_bound` and the weighted value of all supplies | Tables 4, 5, C3 and C7 |
| `results/runs.csv` | every run of ALNS-PDLP, ALNS-CPLEX and ALNS-GPDLP | Tables 4, 5, 7, C4 and C7 |
| `results/progress.zip` | best objective value so far against time in every run of `runs.csv` and `runs_300s.csv`, one CSV file | Figure 8, times in Tables 4, 5 and 7 |
| `results/allocation_times.csv` | solution times of the allocation problem on the final routes of ALNS-PDLP | Table 6 |
| `results/runs_300s.csv` | runs with a time limit of 300 s | Figure 8, Table C5 |
| `results/runs_quantity_only.csv` | runs that maximise the weighted quantity only | Table 8 |
| `results/allocations_total_fairness.csv` | allocations on the final routes of ALNS-PDLP when fairness is measured on the weighted total of all commodities; `objective` is still equation (2) | Section 5.4 |
| `results/runs_sensitivity.csv` | runs on the sensitivity instances | Figure 9, Table C6 |
| `check.py` | checks the solutions and recomputes the objective values | |

The archives of instances and solutions unpack into folders of the same name, `progress.zip` holds the single file `progress.csv`.

## Instance format

Plain text, values separated by spaces.

```
NAME  <name>
N <nodes> M <commodities> K <vehicles> Q <vehicle capacity> T <route limit>
COMMODITIES id beta reference volume
...                                   one line per commodity
NODES id x y type service population supply1 ... supplyM
...                                   one line per node, ids 0 to N+1
TRAVEL
...                                   (N+2) x (N+2) matrix of travel times
```

| Field | Meaning |
|---|---|
| `beta` | weight of one unit of the commodity. The weight per unit of capacity in the paper is `beta / volume` |
| `reference` | need of one person, used to set the weights. It is not a limit on deliveries |
| `volume` | capacity used by one unit |
| `type` | `O` depot (nodes 0 and N+1), `P` pickup node, `D` demand node |
| `service` | service time in minutes |
| `population` | number of people served by a demand node |
| `supply1 ... supplyM` | quantities available at a pickup node |

Travel times are in minutes and may be asymmetric. A location whose supply exceeds one vehicle load is split into several pickup nodes at the same place.

## Solution format

A JSON file with the objective value, the routes (lists of node ids without the depot) and, for every visited node, the quantity of each commodity picked up or delivered, in the unit of the instance.

## Results

| Column | Meaning |
|---|---|
| `objective` | value of the objective function |
| `weighted_quantity` | weighted quantity delivered, without the deduction for differences |
| `population_share_served` | share of the population whose demand node receives goods |
| `mean_gini` | Gini coefficient of the quantity per person, averaged over the commodities |
| `evaluations` | number of candidate route sets evaluated |
| `evaluations_iterated` | evaluations solved by the improved PDLP method, CPLEX or GPDLP. ALNS-PDLP settles the others with the V-RH method or its upper bound, the two other algorithms do not use V-RH |
| `session` | `joint`: the three algorithms ran one after the other in one program for this instance and seed; `separate`: ALNS-PDLP and the two other algorithms ran in two sessions |
| `iterations_needed` | 1 if the V-RH result did not reach the required accuracy (improved PDLP method), always 1 for CPLEX and GPDLP |

The times were measured on an AMD Ryzen 7 7735H with 16 GB of memory under Windows 11, one thread per run and at most five runs at a time. In `allocation_times.csv` one GPDLP solution stopped at the time limit of 40 s before it reached the required accuracy, the mean in Table 6 counts it with 40 s.

## Checking the solutions

Unpack `instances.zip` and `solutions.zip` next to `check.py`. Python 3 is needed, no other packages.

```
python check.py                      # all solutions
python check.py sandiego_K39_T480    # one instance
```

The program checks the time limits, the capacity, the supplies and the order of pickup and delivery, and recomputes the objective value.

## Citation

Please cite the paper when you use the instances or the results, together with the original sources in [SOURCES.md](SOURCES.md).

## 中文说明

本仓库公开论文《考虑公平分配的多商品取送货路径优化》的算例和计算结果。

- **算例**　共82个，来自40个配送网络，包括食品银行、国内城市食品配送和救灾物资配送三类，数据来源和换算方法见 [SOURCES.md](SOURCES.md)。算例文件在 `instances.zip` 中，算例名称由网络名、车辆数 `K` 和最长时间 `T`（分钟）组成，基本数据汇总在 `instances.csv`，文件格式见上文 Instance format。
- **结果**　`results/` 为各算法每次运行的结果，与论文图表的对应关系见上文 Files 一节的表格。`solutions.zip` 为 ALNS-PDLP 在每个算例上得到的最好方案。
- **检验**　将 `instances.zip` 和 `solutions.zip` 解压到 `check.py` 所在的文件夹，运行 `python check.py` 可以检验方案是否满足全部约束，并重新计算目标值。
- **引用**　使用本仓库的数据时，请引用本论文以及 [SOURCES.md](SOURCES.md) 中列出的原始资料。
