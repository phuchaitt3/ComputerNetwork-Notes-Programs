..........
^ Forwarding,Routing
@ Forwarding:local(at each R);
move arriving packets from R input link to approp output link
@ Routing:global(Rs comm to build forwarding tables);
determine src-dst paths taken by packets,
by routing algos(to get Ftable at each R)
@ EX local Ftable:header val 0100,0101;output link 3,2;etc
Compare with dst addr in arriving packet's header

^ General
@ R input port queuing:if datagrams arrive faster
than forwarding rate into switch fabric
Full queue:Drop
@@ Head-of-the-Line(HOL) blocking:queued datagram at front
prevents others in queue from moving forward
@ destination-based forwarding:
forward based only on destination IP(trad)
@ generalized forwarding:
forward based on any set of header field values
@ three major types of switching fabrics:
1 memory
2 bus
3 interconnection net
@ device only has forwarding table
no algo, depends on configuration

^ Interface
connection between host/router and physical link
@ R's typically have multiple I
@ host typically has 1/2 I:Ethernet,wireless

^ Wifi router OP
@ Router:
@ Wireless Access Point
@ Network Switch: Most equipped with multiple Ethernet ports
@ DHCP Server
+ Modem: comm w/ your ISP to bring the internet connection into your home
@ Firewall

^ Packet scheduling
deciding which packet to send next on link
1 FCFS(FIFO)
2 priority
3 round robin
4 weighted fair queueing

^ VC vs DataNet 
@ Network layer provides 2 types of services  
1 Connection-oriented  
% Virtual Circuit  
% Before data transmission, 2 hosts must establish a connection  
2 Connectionless  
% Datagram Network  
% No connection setup required before sending  
@ In a network architecture: only one type of service is supported

^^ VC  
@ Establish, manage, and maintain each connection during data transmission  
@@ 1 virtual path during data transmission  
VC number  
Different on each link  
@@ Each packet has a virtual circuit identifier (VC ID)  
@@ Routers maintain connection state information for passing traffic  
VC ID translation table  
Replaces the VC ID information of packets passing through the router  
@ Routing information: Virtual Circuit number (VC ID)  
@ Used in ATM, X.25, Frame-Relay, etc.

^^ Datagram network  
@ No connection setup required before data transmission  
Routers do not need to manage connection states  
@ Routing information: destination address  
Each router maintains a routing table  
@ Used in the Internet

^^ Routed protocol  
defines how data is encapsulated for transmission over the network  
E.g.: IP (IPv4, IPv6), IPSec, etc.  
@ Routing protocol: Creates routing tables  
@ Routed protocol: Encapsulates packets at the network layer  
<IP packet header>