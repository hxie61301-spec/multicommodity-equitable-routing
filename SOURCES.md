# Sources of the instances

The column `source` of `instances.csv` refers to the entries below. All supplies are weekly quantities for S1 to S5 and quantities of one relief operation for S6 and S7.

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

**Travel times.** S1, S6 and S7 use the road network of OpenStreetMap (© OpenStreetMap contributors, Open Database License) with the routing engine OSRM. S2 uses the published travel times. S3 to S5 use straight-line distances and the average speed of the case.
- Luxen D, Vetter C. Real-time routing with OpenStreetMap data. ACM SIGSPATIAL GIS, 2011: 513-516.
