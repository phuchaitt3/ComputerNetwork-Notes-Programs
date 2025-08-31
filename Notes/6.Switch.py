Ethernet switch
^ Flood
when frame received at switch:
1 record incoming link, MAC address of sending host(org)
2 index switch table using MAC destination address
3 if entry found for destination
then {
if destination on segment from which frame arrived then drop frame
else forward frame on interface indicated by entry
}
else flood:forward on all interfaces except arriving interface
@@ host X:drop
@@ SW X:flood

Ex:
1 A->SW,save record
2 SW Xknow,flood
A' respond,SW send A'
3 A' return A thru SW
use step 1 w/out flood

^ VS R
@ both are store-and-forward:
routers:examine network-layer headers
switches:examine link-layer headers
@ both have forwarding tables:
routers: compute tables using routing algorithms, IP addresses
switches: learn forwarding table using flooding, learning, MAC addresses

^ General
@ examine incoming frame's MAC, selectively forward frame to one-or-more 
outgoing links when frame forwarded on segment, uses CSMA/CD to access segment
@ transparent: hosts unaware of presence of switches
@ plug-and-play, self-learning
switches do not need to be configured

^ Trans links
@ hosts have dedicated, direct connection to switch
@ switches buffer packets
@ Ethernet protocol used on each incoming link, so:
1 no collisions; full duplex
2 each link is its own collision domain
@ switching: A-to-A' and B-to-B' can transmit simultaneously, without collisions
but A-to-A' and C to A' can not happen simultaneously
1 no collision between links
2 but collision in the same link

^ Self-learning
@ each switch has a switch table, each entry:
(MAC address of host, interface to reach host, time stamp)
looks like a routing table
@ switch learns which hosts can be reached through which interfaces:
When frame received, switch learns location of sender: incoming LAN segment
Records sender/location pair in switch table
EX:A send SW thru I1-(A MAC,I1,TTL60)
@ See ^ Flood