## READING_NOTES GK -- 2026-10-20 (CEAR v1.0.32, turn 14) -- Kapsar, Sullender, Liu & Poe (2022), Data in Brief 44, 108531, read in full text

On the Consensus footer. The 'Upgrade to Consensus Pro' line in turn 13 was a mandatory footer the connector attaches and requires me to
reproduce; it is not my recommendation and nothing in our method depends on the paid tier.

Kapsar et al. 2022 (North Pacific and Arctic marine traffic dataset), in literature/.
Q1 p.5 s.2.1: 1,169,510,073 messages in 1,462 daily CSVs; position and static messages separated ("position messages ... are not prone to
   human input error whereas static messages are manually input"); missing coordinates or MMSI shorter than eight digits removed; a speed
   filter at 100 km/h (about 54 kn) on Euclidean speed between successive points removes GPS jumps. Our v0.2 has no between-point filter; Z4.
Q2 p.6, p.8: ship type from the two-digit code (7X cargo, 8X tanker, 30 fishing), static joined to position by MMSI; NA ship types were
   "predominately associated with non-ship entities (aids to navigation, terrestrial AIS receivers, floating platforms) and were removed".
   Our 'other' class holds a non-ship component; B1 adds: an MMSI that never moves all year is a fixed station, not a moored vessel.
Q3 p.7-8, Table 2: unique MMSIs, operating days (MMSI x date), mean and sd of SOG per hex; "a small number of unique ships and a large
   number of operating days would indicate potential lingering activity"; long-fast = > 65 ft and > 10 kn. The sd of SOG separates transit
   cells from lingering cells without a threshold -- a check on our 1 kn rule (Z3).
Q4 p.8-9: daily tracks by linear interpolation; spoofing removed by a 10,000 km daily limit; 30 +- 8 per cent of MMSIs but only 14 per
   cent of messages removed -- many MMSIs with few messages each, as our 'other' will show.
Q5 p.10: satellite passes rose from ~70 to ~700 per day over 2015-2020 while the number of ships detected did not rise: message counts
   measure the receiver, vessel counts measure the fleet -- U1 and G1 from another dataset.
