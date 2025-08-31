ICMP:Internet Control Message Protocol
@ Used by host,R to comm at net-lay
(Mostly sent back to sender when e)
1 E noti:Net,host,pro,port unreachable
2 Congestion(at H,R) noti
3 Timeout noti
4 Echo req/reply (ping)
+ Head e
+ When DG (R A) determines that a dff R on same net segment as host 
would provide a more direct or efficient path to dst,
R A will send an ICMP Redirect message back to the host.

@ XUsed:
1 ICMP msg e itself
2 Broadcast,multi:XOverflow e noti back to sender
3 Frags diff from 1st
----------
^ DHU VS RTO
^^ VS
@ DHU is an explicit error message from a network device
while RTO is a timeout due to the absence of a reply
@ DHU generally points to a configuration or routing problem
@ RTO more diff to diagnose

^^ DHU
@ "I, a router, know there's no path to that network/host."
@ R send R issue back to sender 
@ Causes:
1 A R in the path Xhave an entry in its routing table for the dst net.
2 PC create this e if incorrect DG or subnet mask
3 Dst on diff subnet w/X route
4 Dst LAN, ARP for dst MAC Xreply

^^ RTO
@ "I, your computer, sent a packet & got no response within the expected time."
@ Causes:
1 Host down:Target powered off or disconnected from net
2 Firewall on dstH or any point in the net path block ICMP request(ping)/reply
3 High traffic lead to packets dropped/delayed beyond timeout
4 Faulty net hardware or other issues lose request/reply in transit
5 Req reach dst,but reply lost on way back
^^ Ex
@ RTO:recently cached MAC,send,but off Xreply
@ DHU:ARP fail,e noti w/X send packet
----------
^ traceroute
provides delay measurement from src to R along end-end Inet path towards dst
(identify where a problem or bottleneck)
For all i:
@ sends 3 packets reach R i on path towards dst
(with time-to-live field value of i)
@ R i will return packets to sender
@ sender measures time interval between transmission and reply
(response time for each R hop)
@ *** means no response(probe lost, R not replying)
@ ICMP Echo Requests on Windows, or UDP on Linux/macOS
@ TTL reaches 0:"Time Exceeded" back to src host

@ how many Rs? 13 lines->12 Rs(13 is dest)
@ src of ICMP is the R IP(DG sends on behalf)
@ DNS dead,traceroute not affected cuz use IP

^ Ping (Packet Internet Groper):
Test the reachability & measure the RTT between src& dst H.
@ Sends ICMP Echo Req packs to IP/domain name & waits for 
ICMP Echo Reply packets from the destination. 
----------
^ Type-Code-Desc
0 0 echo reply
3 0 destination network unreachable
3 1 destination host unreachable
3 2 destination protocol unreachable
3 3 destination port unreachable
3 4 fragment not allowed
3 5 wrong src route
3 6 destination network unknown
3 7 destination host unknown
4 0 source quench (congestion control)
8 0 echo request
9 0 router advertisement
10 0 router discovery
11 0 TTL expired(traceroute-noti sent back to sender)
11 1 OutOfTime reconstruct fragments
12 0 IP header bad