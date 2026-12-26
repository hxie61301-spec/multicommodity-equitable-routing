# Sources of the instances

The column `source` of `instances.csv` refers to the entries below. All supplies are weekly quantities for S1 to S5, quantities of one relief operation for S6 and S7, and stocks on hand for S8.

**S1 Counties of the United States.** Pickup nodes are food retailers and wholesalers, demand nodes are food banks, pantries and soup kitchens of the Excess Food Opportunities Map. The lower estimate of excess food divided by 52 is the weekly supply. Mixed stores are divided into four commodities with the retail food loss shares of the Economic Research Service. The low-income population of each census tract is assigned to the nearest demand node.
- U.S. Environmental Protection Agency. Excess Food Opportunities Map, version 3.1. https://www.epa.gov/system/files/documents/2025-02/efom_v3_1_technical_methodology.pdf
- U.S. Department of Agriculture, Economic Research Service. Food Access Research Atlas. https://www.ers.usda.gov/data-products/food-access-research-atlas/
- Buzby J C, Wells H F, Bentley J. ERS's food loss data help inform the food waste discussion, 2013. https://www.ers.usda.gov/amber-waves/2013/june/ers-food-loss-data-help-inform-the-food-waste-discussion

**S2 Food banks of Houston and Israel.** Locations, travel times, service times, capacity, population and total supply of each donor are taken from the literature. The total supply is divided into four commodities according to the business of the donor.
- Eisenhandler O, Tzur M. The Humanitarian Pickup and Distribution Problem. Operations Research, 2019, 67(1): 10-32. https://doi.org/10.1287/opre.2018.1751
- Eisenhandler O, Tzur M. A Segment-Based Formulation and a Matheuristic for the Humanitarian Pickup and Distribution Problem. Transportation Science, 2019, 53(5): 1389-1408.

**S3 Shanghai.** Warehouses, customers, vehicles and working hours of a published distribution case. Population is derived from the quantities required by the customers, supply from the share of local production.
- Zhu M, Zhou X, Wang X. PLOS ONE, 2025, 20(6): e0323574. https://doi.org/10.1371/journal.pone.0323574
- Zhang H, Jiang Q. Frontiers in Nutrition, 2026, 13: 1868446. https://doi.org/10.3389/fnut.2026.1868446

**S4 Beijing, network 1.** Same treatment as S3.
- Shi H, Hong Y, Zhang Q, et al. Entropy, 2025, 27(5): 540. https://doi.org/10.3390/e27050540

**S5 Beijing, network 2.** Same treatment as S3.
- Li Y, Liao W, Huang Y. PLOS ONE, 2025, 20(2): e0318765. https://doi.org/10.1371/journal.pone.0318765

**S6 Nantou, Chi-Chi earthquake of 1999.** Supplies of bottled water and meal boxes, shelters and vehicles of a published case. The shelters are placed at the township offices, volumes are taken from a second case of the same earthquake.
- Lu C C, Ying K C, Chen H J. Transportation Research Part E, 2016, 93: 1-20. https://doi.org/10.1016/j.tre.2016.05.002
- Tzeng G H, Cheng H J, Huang T D. Transportation Research Part E, 2007, 43(6): 673-686. https://doi.org/10.1016/j.tre.2006.10.012

**S7 Wenchuan earthquake of 2008.** Supplies of food and quilts and vehicles of published cases. The demand nodes are the townships of the ten most severely affected counties with the population of the 2010 census.
- Xiong X, Zhao F, Wang Y, et al. Mathematical Problems in Engineering, 2019, 2019: 1629321. https://doi.org/10.1155/2019/1629321
- Xiong Y N, Zhou X Y. Journal of WUT (Information & Management Engineering), 2024, 46(4): 534-541. https://doi.org/10.3963/j.issn.2095-3852.2024.04.003
- Brinkhoff T. City Population: Townships of China, 2010 census. https://www.citypopulation.de/en/china/townships/

**S8 Hualien County and New Taipei City (Taiwan, China).** Pickup nodes are the places where the authorities store sleeping bags, sleeping mats, blankets and quilts, and folding beds. Repeated entries and damaged pieces are left out. Demand nodes are the evacuation shelters usable for the kind of disaster given below, and the published capacity of a shelter is its population. Every person needs one piece of each of the four goods, which are equally important. The vehicle is a 1.5 t truck of 4.5045 cubic metres (second case of S6). Four shelters whose published position is clearly wrong are placed in their village.

| Network | Area | Shelters for |
|---|---|---|
| `hualien1` | north: Hualien, Ji'an, Xincheng, Xiulin | earthquake |
| `hualien2` | centre: Shoufeng, Fenglin, Guangfu, Fengbin, Wanrong | earthquake |
| `hualien3` | south: Ruisui, Yuli, Zhuoxi, Fuli | flood |
| `hualien4` | whole county | earthquake |
| `hualien5` | whole county | flood |
| `newtaipei1` | east: Shenkeng, Shuangxi, Gongliao | earthquake |
| `newtaipei2` | west: Tamsui, Bali, Luzhou | earthquake |

- Hualien County. Inventory of relief supplies and equipment, 2025. https://ws.hl.gov.tw/Download.ashx?u=LzAwMS9VcGxvYWQvNDgxL3JlbGZpbGUvMjIwMjkvMTkyMTY4LzBhY2I3YWVhLTAxMGMtNGMwNy1hMzEzLThhZDllMjA4MWQ2Yy5wZGY%3D&n=MTE05bm05bqm6Iqx6JOu57ij5rCR55Sf54mp6LOH5pqo6KOd5YKZ5Zmo5p2Q55uk6bue6KGoLnBkZg%3D%3D&icon=.pdf
- New Taipei City, district offices. Quantities of relief supplies for natural disasters, November 2024 to January 2026: [Bali](https://www.bali.ntpc.gov.tw/userfiles/3180200/files/10311.pdf), [Tamsui](https://www.tamsui.ntpc.gov.tw/userfiles/3120400/files/%E6%96%B0%E5%8C%97%E5%B8%82%E6%B7%A1%E6%B0%B4%E5%8D%80%E5%85%AC%E6%89%80%E5%A4%A9%E7%84%B6%E7%81%BD%E5%AE%B3%E6%B0%91%E7%94%9F%E6%95%91%E6%BF%9F%E7%89%A9%E8%B3%87%E6%95%B8%E9%87%8F%E7%B5%B1%E8%A8%88%E8%A1%A81140526.pdf), [Luzhou](https://www.luzhou.ntpc.gov.tw/userfiles/9530212/files/%E6%96%B0%E5%8C%97%E5%B8%82%E8%98%86%E6%B4%B2%E5%8D%80%E5%85%AC%E6%89%80%E5%A4%A9%E7%84%B6%E7%81%BD%E5%AE%B3%E6%B0%91%E7%94%9F%E6%95%91%E6%BF%9F%E7%89%A9%E8%B3%87%E6%95%B8%E9%87%8F%E7%B5%B1%E8%A8%88%E8%A1%A8%28114%E5%B9%B410%E6%9C%88%29.pdf), [Shenkeng](https://www.shenkeng.ntpc.gov.tw/userfiles/3190200/files/%E6%96%B0%E5%8C%97%E5%B8%82115%E5%B9%B41_%E6%9C%88%E6%B7%B1%E5%9D%91%E5%8D%80%E5%85%AC%E6%89%80%E5%A4%A9%E7%84%B6%E7%81%BD%E5%AE%B3%E6%B0%91%E7%94%9F%E6%95%91%E6%BF%9F%E7%89%A9%E8%B3%87%E6%95%B8%E9%87%8F%E7%B5%B1%E8%A8%88%E8%A1%A8.pdf), [Shuangxi](https://www.shuangxi.ntpc.gov.tw/userfiles/3270500/files/%E6%96%B0%E5%8C%97%E5%B8%82%E9%9B%99%E6%BA%AA%E5%8D%80%E5%85%AC%E6%89%80%E5%A4%A9%E7%84%B6%E7%81%BD%E5%AE%B3%E6%B0%91%E7%94%9F%E6%95%91%E6%BF%9F%E7%89%A9%E8%B3%87%E6%95%B8%E9%87%8F%E7%B5%B1%E8%A8%88%E8%A1%A8-1141104.pdf), [Gongliao](https://www.gongliao.ntpc.gov.tw/uploaddowndoc?dis=gongliao02&file=gongliao02/202504251318180.pdf).
- Locations of evacuation shelters, open data, dataset 73242, Open Government Data License, version 1.0. https://data.gov.tw/dataset/73242
- Volumes: sleeping bag from Tzeng et al. (2007), see S6; mat and blanket from Logistics Cluster, Logistics Operational Guide, https://log.logcluster.org/en/finding-cargo-dimensions-0; folding bed from the packing size in a public tender of the Pudong New Area Emergency Management Bureau, Shanghai, 2026.

**Travel times.** S1, S6, S7 and S8 use the road network of OpenStreetMap (© OpenStreetMap contributors, Open Database License) with the routing engine OSRM. S2 uses the published travel times. S3 to S5 use straight-line distances and the average speed of the case.
- Luxen D, Vetter C. Real-time routing with OpenStreetMap data. ACM SIGSPATIAL GIS, 2011: 513-516.
