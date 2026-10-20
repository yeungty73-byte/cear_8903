# 2024 Maritime Freight Carbon Emission in the U.S. using AIS data from 2018 to 2022.txt -- radius 1.114 (edge length 1/PMI), seeds ['stop point', 'auxiliary engine', 'activity-based', 'median filter'], 7 phrases in radius, 2 paragraphs, coverage 7/7

## p.1 para 1 -- hits: activity-based; activity-based bottom-up; bottom-up approach

www.nature.com/scientificdata
Maritime Freight Carbon Emission in the U.S. using AIS data from 2018 to 2022
Cheng Cheng1,2,5, Zengshuang Li1,5, Yuting Yan3, Qiang Cui   4 ✉, Yong Zhang1 & Lei Liu1
Global maritime emissions, a 3% contributor to greenhouse gases, anticipate a surge of 90–130% by 2050. Regulatory challenges persist due to international governance gaps. Legislative strides, including the EU Emission Trading System, highlight global efforts. In the U.S., despite legislative commitment, consensus hurdles impede cross-regional carbon management. Prevailing top-down emissions estimation methods warrant scrutiny. This paper unveils U.S. maritime emissions intricacies, focusing on carbon accounting, transfer, and compensation for cargo and tanker vessels. Leveraging
AIS data (2018–2022), an activity-based/bottom-up approach navigates emissions calculations, aiming to reshape understanding and foster strategic reductions. The study bridges gaps in U.S. maritime emission research, promising insights into transfer and compensation dynamics. By concentrating on high-impact vessel types, it contributes to emissions mitigation strategies, steering towards a sustainable U.S. maritime future.
Background & Summary
The maritime sector has emerged as the swiftest-growing contributor to greenhouse gas (GHG) emissions globally, accounting for approximately 3% of the total and experiencing a 20% increase over the last decade1. With the escalating demand for maritime transport, emissions are anticipated to surge by 90–130% by 2050 compared to 20082, contradicting the temperature control objectives of the Paris Agreement and necessitating immediate emission reductions in maritime transportation. However, the international nature of maritime transport keeps it beyond the scope of the Paris Agreement, lacking governmental control and forming a regulatory gray area for carbon emission reduction.
In January 2023, the EU’s legislative bodies reached an agreement to integrate shipping into its Emission
Trading System (EU ETS). Pending final adoption by the EU, ships with a gross tonnage (GT) above 5000 engaged in the commercial transport of cargo or passengers within the EU will be obligated to obtain and surrender emission allowances for their CO2 emissions starting from 20243.
The United States, endowed with a well-established maritime transportation system, actively participates in carbon reduction initiatives within the maritime transport sector. Proposed legislations, such as the “U.S.
Proposes Legislation to Tax Marine Carbon Fuels and Port Emissions,” exemplify these efforts. Nevertheless, achieving consensus on crucial aspects of cross-regional carbon management or taxation in maritime transport proves to be a challenge. Disputes persist over responsibilities for greenhouse gas emissions and compensation mechanisms for affected parties4.
The assessment of maritime carbon emissions is of paramount importance in the realm of global environmental stewardship. Esteemed organizations such as the International Maritime Organization (IMO), European
Environment Agency (EEA), and U.S. Environmental Protection Agency (EPA) have delineated two fundamental methodologies for estimating shipping air pollutants: the fuel-based approach, relying on direct observations, and the activity-based approach, integrating statistical analyses of activity data with country-specific emission factors5,6. The former represents a top-down methodology, calculating emissions without spatial specifics7–9,
1School of Transportation, Southeast University, Nanjing, 211189, China. 2Key Laboratory of Transport Industry of Comprehensive Transportation Theory (Nanjing Modern Multimodal Transportation Laboratory), Ministry of
Transport, Beijing, P. R. China. 3Yangtze River Delta Carbon Neutrality Strategy Development Institute, Southeast
University, Nanjing, 211189, China. 4School of Economics and Management, Southeast University, Nanjing, 211189,
China. 5These authors contributed equally: Cheng Cheng, Zengshuang Li. ✉e-mail: cuiqiang@seu.edu.cn
Data Descriptor
OPEN

## p.12 para 1 -- hits: median filter; auxiliary engine; activity-based; stop point; points

www.nature.com/scientificdata www.nature.com/scientificdata/
Ships from 2018 to 2022.xlsx43” illustrates the carbon transfer of U.S. freight ships from 2018 to 2022. The first column of the file represents the year. The second column of this file contains the states with carbon transfer out, and the first row lists the states with carbon transfer in.
Technical Validation
Accuracy analysis.
In this section, we discuss the accuracy of the results. We have not found direct data on maritime freight transportation in the U.S., and we can only deduce it through indirect data. In our approach, we initially extract information about various types of freight vessels (i.e., general cargo ships and tankers) from
AIS data within U.S. territorial waters to enhance reliability. Subsequently, a median filter was utilized to clean the data. Next, we developed carbon emission models for stop points and move points, which are calculated based on multiple factors including timestamp, location, speed, average power for both main and auxiliary engine, and other parameters. To enhance the precision of our carbon emission calculation, we transitioned from using Euclidean distance to the Haversine formula. Our results reveal that in 2018, total carbon emissions from U.S. freight vessels amounted to 14.41 million tons. According to the Inventory of U.S. Greenhouse
Gas Emissions and Sinks 1990–2018, the national inventory that the U.S. prepares annually under the United
Nations Framework Convention on Climate Change (UNFCCC), the carbon emission generated by freight ships was 13.9 million tons44. The error is 3.67%, which may be attributed to the utilization of average engine power.
Considering the errors in the statistical process, the accuracy of the calculation method in this paper is relatively high. Furthermore, since our data is accurate for each vessel, using our method to calculate carbon emission is meaningful.
Comparisons with existing emission databases.
Since there are few databases on carbon emission from the U.S. maritime freight transport industry, the data in this article supplement existing data. Furthermore, the data in this article is accurate for the carbon emission of each vessel, and the data scale is more accurate.
Code availability
The data calculation was primarily performed by PyCharm Community Edition 2022.1.3, with Python 3.11 runtime environment (hosted on an Intel i5-1135G7 CPU @ 2.4 GHz, 16 GB RAM, and Windows 11 operating system). The custom code includes parameters that are integral to the dataset generation process. Specifically, the minimum stay time (“thre_sail”) is set to 1 hour, the minimum sailing time (“thre_stop”) is set to 1 hour, and the distance to the nearest port(“thre_shold”) is set to 0.2°. Researchers and interested parties can access the code through the provided, subject to the authors’ permission. The detailed codes can be found in Supplementary information.
Received: 12 December 2023; Accepted: 20 May 2024;
Published: xx xx xxxx
References
1. Review of Maritime Transport 2023 | UNCTAD. https://unctad.org/publication/review-maritime-transport-2023.
2. Fourth Greenhouse Gas Study 2020. https://www.imo.org/en/OurWork/Environment/Pages/Fourth-IMO-Greenhouse-GasStudy-2020.aspx.
3. Zhu, M., Shen, S. & Shi, W. Carbon emission allowance allocation based on a bi-level multi-objective model in maritime shipping.
J. Ocean and Coastal Management 241 (2023).
4. US Proposes Legislation to Tax Marine Carbon Fuels and Port Emissions. The Maritime Executive https://maritime-executive.com/ article/us-proposed-legislation-to-tax-marine-carbon-fuels-and-port-emissions.
5. Wang, K. et al. A comprehensive review on the prediction of ship energy consumption and pollution gas emissions. J. Ocean
Engineering 266 (2022).
6. Miola, A. & Ciuffo, B. Estimating air emissions from ships: Meta-analysis of modelling approaches and available data sources.
J. Atmospheric Environment 45, 2242–2251 (2011).
7. Nunes, R. A. O., Alvim-Ferraz, M. C. M., Martins, F. G. & Sousa, S. I. V. The activity-based methodology to assess ship emissions
- A review. J. Environmental Pollution 231, 87–103 (2017).
8. Eyring, V. et al. Transport impacts on atmosphere and climate: Shipping. J. Atmospheric Environment 44, 4735–4771 (2010).
9. EEA. EMEP/EEA Air Pollutant Emission Inventory Guidebook 2019. https://www.eea.europa.eu/publications/emep-eeaguidebook-2019 (2019).
10. Liu, H. et al. Health and climate impacts of ocean-going vessels in East Asia. J. Nature Clim Change 6, 1037–1041 (2016).
11. Hulskotte, J. H. J. & Denier van der Gon, H. A. C. Fuel consumption and associated emissions from seagoing ships at berth derived from an on-board survey. J. Atmospheric Environment 44, 1229–1236 (2010).
12. Semab, B., Iqbal, K. M. J., Amir, S. & Tariq, M. A. U. R. Development of greenhouse gas emissions baseline and identification of carbon offset cost for maritime vessels of a developing country. J. Frontiers in Environmental Science 10, (2023).
13. Jalkanen, J.-P. et al. A modelling system for the exhaust emissions of marine traffic and its application in the Baltic Sea area. J. Atmospheric Chemistry and Physics 9, 9209–9223 (2009).
14. Xiao, G., Wang, T., Chen, X. & Zhou, L. Evaluation of Ship Pollutant Emissions in the Ports of Los Angeles and Long Beach. J. Journal of Marine Science and Engineering 10 (2022).
15. Gan, L. et al. Ship exhaust emission estimation and analysis using Automatic Identification System data: The west area of Shenzhen port, China, as a case study. J. Ocean and Coastal Management 226, 106245 (2022).
16. Huang, L. et al. Dynamic calculation of ship exhaust emissions based on real-time AIS data. J. Transportation Research Part D
Transport and Environment 80, 102277 (2020).
17. Peng, X. et al. A sampling method for calculating regional ship emission inventories. J. Transportation Research Part D Transport and
Environment 89 (2020).
18. Weng, J., Shi, K., Gan, X., Li, G. & Huang, Z. Ship emission estimation with high spatial-temporal resolution in the Yangtze River estuary using AIS data. J. Journal of Cleaner Production 248 (2020).
19. Zhou, C. et al. Identification and analysis of ship carbon emission hotspots based on data field theory: A case study in Wuhan Port.
J. Ocean and Coastal Management 235, 106479 (2023).

