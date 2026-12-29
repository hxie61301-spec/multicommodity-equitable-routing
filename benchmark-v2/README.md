# 多商品取送货与公平分配算例

## 当前数据版本

[下载算例](instances.zip) · [算例索引](instances.csv) · [固定路线](routes.jsonl) · [校验值](SHA256SUMS)

本目录收录 25 个配送网络的 68 个不同输入，以及 820 组固定车辆停靠顺序。一个网络可对应不同车辆数或配送时限。同一输入出现在多个实验时只保存一次。食品供应、服务人口和车队参数包含模型设定，使用这些数据时应将结果理解为计算实验。

本版重新构建了美国县域网络的需求权重、候选站和行驶时间矩阵。北京四站取代奥兰治小规模情景。花莲情景不在当前清单中。**旧版 82 例所对应的解、运行结果和敏感性分析仅适用于旧版输入，不能用于核验本目录的算例。** 本目录仅发布算例数据和路线输入。

## How to use the benchmark

The current release contains 68 distinct instances on 25 networks. It supersedes the earlier 82-instance benchmark for the current experiments. Never join this release with the earlier solution files by instance name. Check the input digest first.

1. Extract `instances.zip` to obtain `instances/<instance>.txt`. The CSV is encoded as UTF-8. The SHA-256 column refers to uncompressed file bytes.
2. Select a scenario in `instances.csv`. The columns give the network, source group, node counts, fleet size, commodity count, vehicle capacity, time budget in minutes and population weight. The two reachability columns count pickup and demand nodes with no feasible depot–pickup–demand–depot trip. The columns do not test feasibility of serving all sites in a single plan.
3. `experiments` lists scenario identifiers in the small-instance comparison (T4), multi-vehicle comparison (T5), solver substitution (T7) and fairness formulation comparison (T8). These contain 16, 32, 45 and 8 scenarios respectively, with overlap. Identifiers are stable keys and may have gaps.
4. `routes.jsonl` contains one fixed-route allocation input per line, with a group ID, instance key, segment count and a list of vehicle routes. Routes exclude depot IDs. The 820 groups use 29 of the instances. They were selected for allocation problems that require iteration after preprocessing. Their timing distribution is conditional on this criterion.

### File layout

| Field | Meaning |
| --- | --- |
| NAME | Input identifier |
| N, U, K, Q, T, SPEED | Non-depot nodes, commodities, available vehicles, capacity per vehicle, minutes per route and nominal speed |
| COMMODITIES | One line per commodity. Zero-based index, objective weight, reference requirement per person and capacity used per unit |
| NODES | ID, coordinates, type, service minutes, population weight and one supply quantity per commodity |
| TRAVEL | Square matrix of driving times in minutes, indexed by node ID. Use the supplied matrix, including return arcs |

Nodes 0 and N+1 represent the depot. P denotes a pickup, D a delivery. Several pickup lots can share coordinates. Node membership is optional. Vehicles depart empty, respect their capacity along the entire route, and return empty. Each non-depot node is visited at most once. The objective aggregates commodity-specific delivered quantities and subtracts population-weighted inequality. The reference requirement does not impose a delivery cap in this benchmark. A leading delivery without prior pickup and a trailing pickup without later delivery can only receive zero flow. Segments count consecutive delivery blocks, including a leading block with zero effective supply.

## 数据来源和构造

| 组别 | 输入数 | 原始资料及转换 |
| --- | ---: | --- |
| S1 美国县域 | 18 | 10 个县域的 [EPA 食品供应与救助站点](https://www.epa.gov/sustainable-management-food/excess-food-opportunities-map)、[Census 县界](https://www.census.gov/geographies/mapping-files/time-series/geo/tiger-line-file.2020.html)及 [ACS C17002](https://api.census.gov/data/2024/acs/acs5/groups/C17002.html)。把供给转换为周供给并构造四类商品。 |
| S2 食物银行 | 6 | 休斯敦和以色列情景，按 [Eisenhandler 和 Tzur 的研究](https://doi.org/10.1287/opre.2018.1751)及相应分段研究改编，按捐赠者类别拆分商品。 |
| S3 上海 | 8 | [Zhu 等](https://doi.org/10.1371/journal.pone.0323574)的城市配送网络。 |
| S4 北京甲 | 10 | [Shi 等](https://doi.org/10.3390/e27050540)的城市配送网络。 |
| S5 北京乙 | 11 | [Li 等](https://doi.org/10.1371/journal.pone.0318765)的配送数据。北京四站采用 S1、S3、S4、S5 四处取货点和 3、18、26、43、51、54 六处需求点，车容量设为 600。 |
| S6 南投 | 4 | [Lu 等](https://doi.org/10.1016/j.tre.2016.05.002)与 [Tzeng 等](https://doi.org/10.1016/j.tre.2006.10.012)的灾害配送研究，设置饮用水和餐盒两类物资。 |
| S7 汶川 | 3 | [Xiong 等](https://doi.org/10.1155/2019/1629321)、[相关配送研究](https://doi.org/10.3963/j.issn.2095-3852.2024.04.003)与[乡镇人口资料](https://www.citypopulation.de/en/china/townships/)，设置食品和棉被两类物资。 |
| S8 新北 | 8 | 新北各区救灾物资库存统计和[消防署避难收容处所资料](https://data.gov.tw/dataset/73242)，以公布的收容容量表示服务人口。开放资料依政府资料开放授权条款第 1 版使用。 |

S1 使用 2020—2024 年 ACS 五年估计。各普查区的受助人口代理值等于 C17002 的第 2 至 7 档人数之和，用第 1 档减第 8 档交叉核对。根据县界筛选站点，合并同址记录，以球面距离将普查区内部代表点分配给本县最近的合格站点，汇总后剔除零权重站点。区域食品银行可在服务县外，往返时间均计入路线。该分配属于服务范围假设，不代表逐户实际受助记录。

S3 至 S5 依据需求及[食物供给研究](https://doi.org/10.3389/fnut.2026.1868446)构造多商品供给和人口权重。部分输入是小规模子网。城市配送位置和救援场景参数需分别理解。

Travel times for the county and disaster networks are based on [OpenStreetMap](https://www.openstreetmap.org/copyright) © OpenStreetMap contributors, under the Open Database License, and [OSRM](https://project-osrm.org/). The food-bank examples retain the published travel times. The urban distribution scenarios use the travel times constructed from the respective case coordinates and speeds. Please cite the original sources for the networks you use. Rights in underlying material remain with the respective sources.
