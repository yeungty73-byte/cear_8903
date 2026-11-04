# 2008 Planning local container drayage operations given a port access appointment system.txt -- radius 2.485 (edge length 1/PMI), seeds ['slot capacity', 'fleet size', 'drivers'], 4 phrases in radius, 4 paragraphs of 98 (R4b), coverage 4/4

## p.2 para 2 -- hits: drivers; move

1.1. Port access control systems and efficiency
Until recently, most US seaport terminals allowed unscheduled access by drayage trucks. At unscheduled terminals, trucks may arrive to pick up and drop offcontainers any time within gate operating hours. Since the terminal operator has little control over arrivals, such systems may be inefficient; there may be certain time periods during the day when resources are idle, and others when capacity is exceeded. Unscheduled systems can also lead to drayage firm inefficiency. Drivers may experience unnecessary waiting time if they arrive during peak periods, which reduce their available time to perform loaded moves.

## p.2 para 3 -- hits: drivers

In response to growing truck congestion problems both within and outside port gates, many US port terminal operators are now deploying access control systems. Under such systems, drayage firms can make reservations that allow truck access during specific time windows. The terminal operator then limits the total number of appointments available within each time window in order to manage congestion. Predictable workloads enable better resource scheduling and gate productivity for terminal operators, and reduced access wait time allows drayage firms to better utilize tractors and drivers.

## p.5 para 5 -- hits: slot capacity; fleet size; move

A formulation for ACDP(I) that determines the best set of requests to serve given R0 is now:
minimize
X i2C piyi subject to :
X r2R0 airxr þ yi P 1
8i 2 C
X r2R0 bjrxr 6 jj
8sj 2 T xr 2 f0; 1g
8r 2 R0
We note that the objective of ACDP(I) only considers the penalty costs for uncovered requests, and does not consider fleet size costs. Thus, one can determine the minimum penalty subset of requests to serve regardless of
fleet size by including in R0 only the set of all time-feasible single-access routes. A single access route is one where the operating vehicle visits the port exactly one time (and therefore consumes one unit of some time slot access capacity). The single-access route set R0 includes all single container move request routes (e.g.,
{D,Ei,P,D} or {D,P,Ik,D}) for each feasible time slot, and all exporter–importer paired routes ({D,Ei,
P,Ik,D}) for each feasible time slot.

## p.5 para 6 -- hits: move

4.2. ACDP(II): determining best scheduled vehicle routes
Let C0 (n = jC0j) be the set of feasible move requests determined after solving ACDP(I). To formulate an integer programming model for ACDP(II) given C0, let R be the set of all feasible scheduled single-vehicle

