# 2024 Port calls and vessel trajectory dataset in the Caribbean with accurate port quays survey.txt -- radius 1.079 (edge length 1/PMI), seeds ['call', 'berth', 'quay', 'confidence', 'speed threshold'], 5 phrases in radius, 1 paragraphs, coverage 4/5

## p.16 para 1 -- hits: speed threshold; quay; berth; conf

Fig. 7. Schematic succession of operations leading to the published port calls.
Our differentiation of berthing structures was designed as follows: a wharf is a platform on stilts along which a ship docks; offshore are berthing structure not connected to land; quays are all other berthing structures.
Using aerial photos or satellite images taken vertically, it is not always easy to see the difference between quays and wharves. To limit some of the bias, a second photo-interpreter reexplored the entire dataset to standardise interpretation.
4.1.4. Reference data from UNCTAD
Data sourced from UNCTAD (United Nations Conference on Trade and Development) is abundant but is aggregated at the level of countries or dependencies, rather than individual ports.
To evaluate our port call computations, we used a table extracted from the UNCTAD website
[ 3 ], which we subsequently restructured within our own database. This modified table delineates the annual number of port calls for various vessel types—namely, liquid bulk, dry bulk, dry breakbulk, liquefied petroleum gas, liquefied natural gas, roll-on roll-off vessels, container ships, and passenger vessels—across different territories for the year 2019.
4.2. Port call extraction software
In this section, we describe the method used for the generation of the set of port calls, which has been tested and validated as shown in [ 5 ].
The computation of port calls is performed in three steps, as shown in Fig. 7 . First, AIS data is retrieved and the string of data points that display the behaviour of a port call are individuated into Raw Computed Port Calls (RCPCs), for which characteristics such as the length and the location are computed. Then, two consecutive operations, namely the concatenation and the merge, are performed, generating the set of Actual Port Calls (APCs) that we will use for the remainder of this article. The first step is shown in Section 4.2.1 and both concatenation and merge operations are shown in Section 4.2.2 .
4.2.1. Computation of raw calls
The first step of the generation of the port calls dataset is the computation of raw port calls.
Raw computed port calls (RCPC) are generated as follows: we consider all AIS messages sent with a recorded position within a buffer of ca. 600m around the surveyed quays and wharves.
Out of this reduced dataset, each vessel trajectory is considered separately and, in succession, all cases for which the speed over ground of a vessel goes below the speed threshold of 0.5kn then, after some time (very short or very long), provided that the vessel has remained in the vicinity of the same port, its speed over ground goes up, crossing again the speed threshold of 0.5kn, constitute a raw port call [ 12 ]. Fig. 8 shows the algorithmic procedure for the computation of those port calls.
4.2.2. Artefact removal using concatenation and merging
To produce the final table encompassing all ports of call, two distinct and sequential processes are employed. Initially, a series of Raw Consecutive Port Calls (RCPCs) are concatenated, forming what are termed Concatenated Port Calls (CPCs). Following this, the CPCs undergo a

