Build RTable:
^ Static:Manually config&updated by humans.
@ Know:Net design
---------
^ Dynamic:Learned(automatically).
@ X know
@ Using Routing Protocols:
@@ Collecting information via packets
@@ Components:
% Sending and receiving information from other routers
% Calculating the optimal path
% Reacting to changes
@ Auto update

^^ Distance Vector:
@ Sends periodically
@ Sends the entire routing table
@ Each R builds a complete topological map of entire net.
@ Examples:RIP,IGRP,EIGRP,Babel,DSDV
1 Routing Information Protocol (RIP)
uses hop count as primary metric, best suited for smaller net
2 Interior Gateway Routing Protocol (IGRP)
bandwidth and delay as metrics, now largely replaced by EIGRP
3 Enhanced Interior Gateway Routing Protocol (EIGRP)
fast convergence and efficient use of bandwidth
4 Babel
wired&wireless,robustness&efficiency in dynamic environments
5 Destination-Sequenced Distance-Vector (DSDV)
mobile ad-hoc net(MANETs),prevent routing loops using seq#

^^ Link State:
@ Sends upon change
@ Each R only exchanges routing info w/ its direct neighbors.
@ Examples:OSPF,IS-IS,OLSR,NLSP
1 Open Shortest Path First (OSPF)
widely used,builds complete topo map of net within
an Autonomous System to calculate shortest paths.
2 Intermediate System to Intermediate System (IS-IS)
similar to OSPF,commonly used by ISPs in large-scale net.
3 Optimized Link State Routing Protocol (OLSR)
mobile ad-hoc net(MANETs) to reduce routing overhead
4 NetWare Link Services Protocol (NLSP)
Novell NetWare's IPX protocol, now largely obsolete
@ Sends link state information (or "sends connection status")
Link State Advertisement(LSA)/Link State Packet(LSP)
1 ID of the advertising router.
2 List of direct links connected to that router.
3 Status of each link (e.g., active or inactive).
4 Cost(metric)/bandwidth of each link to reach those neighbors.
5 IP of the neighboring routers at the other end of the link.

^^ Path-Vector
BGP (Border Gateway Protocol): 
The only and most widely used Exterior Gateway Protocol on the Inet today. 
BGP exchanges routing information between Autonomous Systems, 
helping large networks of ISPs connect with each other.