^ Throughput
@ rate(b/time)at which b are being sent from sender to receiver
1 instantaneous: rate at given point in time
2 average: rate over longer period of time
@ bandwith (bang thong) VS throughput (thong luong
@@ bandwith ideal,max,if only 1 use
@ average end-end throughput=min bps
@ bottleneck link:link on end-end path that constrains end-end throughput
@ per-connection end-end throughput:
min(Rc,Rs,R/10) (/10 cuz 10 thru R)
in practice: Rc or Rs is often bottleneck
..........
^ Inet nuts&bolts
1 Billions of connected computing devices:
hosts = end systems
running network apps at Internet's edge
Net apps Xrun:R,SW,etc
2 Packet switches: forward packets (chunks of data)
routers, switches
3 Communication links
4 Networks:collection of devices, R, links: managed by an org

@ Internet: network of networks
Interconnected ISPs
@ protocols are everywhere
@ Internet  standards
RFC: Request for Comments
IETF: Internet Engineering Task Force

1 Net edge:
hosts: clients and servers
servers often in data centers
2 Access networks, physical media:
wired, wireless communication links
<Access net>
3 Network core:
interconnected routers
network of networks
----------
^ Inet service view
@ Infrastructure(soft+hard) that provides services to apps
@ provides programming interface to distributed apps:
1 hooks allowing sending/receiving apps to connect Inet trans service
2 provides service options,~postal service
----------
^ Access net
^^ cable-based access
@ frequency division multiplexing (FDM): 
diff channels transmitted in diff frequency bands
@ HFC: hybrid fiber coax
@ network of cable, fiber attaches homes to ISP router
homes share access network to cable headend

^^ digital subscriber line (DSL)
@ use existing telephone line to central office DSLAM
1 data over DSL phone line goes to Internet
2 voice over DSL phone line goes to telephone net 

^^ home networks

^^ Wireless access networks
Shared wireless access net connects end system to R via base station/access point
1 Wireless local area networks (WLANs)
@ typically within or around building (~100 ft)
@ 802.11b/g/n (WiFi): 11, 54, 450 Mbps transmission rate
2 Wide-area cellular access networks
@ provided by mobile, cellular network operator (10's km)
@ 10's Mbps
@ 4G cellular networks (5G coming)

^^ enterprise networks
@ companies, universities, etc.
@ mix of wired, wireless link technologies, connecting a mix of SW&R
1 Ethernet: wired access at 100Mbps, 1Gbps, 10Gbps
2 WiFi: wireless access points at 11, 54, 450 Mbps

^^ data center networks
high-bandwidth links (10s to 100s Gbps) connect hundreds to thousands
of servers together, and to Internet
----------
^ Net core:mesh of interconnected routers
<Packet/circuit switch>
<Routing,Forwarding>

^ Access net VS core net:
@ AN:connect edge hosts to edge of ISP network;
Base station-R,AP-R,edge R/switch at local net(mobile,home,enterprise) 
@ CN:trans huge volumes of data  at very high speeds between 
major aggregation points (cities,data centers,&other providers);
Local/regional,national/global ISP,content provider core Rs
----------
^ Links: physical media
@ bit: propagates between transmitter/receiver pairs
@ physical link: what lies between transmitter & receiver
@ guided media: signals propagate in solid media: copper, fiber, coax
@ unguided media: signals propagate freely, e.g., radio