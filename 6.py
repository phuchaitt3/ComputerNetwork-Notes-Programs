^ MAC Media Access Control addr
@ MAC (or LAN or physical or Ethernet) addr
@ func:used "locally" to get frame from 1I to another physically-connected I
(same subnet,in IP-addressing sense)
@ 48b (most LANs) burned in NIC ROM,sometimes software settable
@ 1A-2F-BB-76-09-AD:hexadecimal (base 16) notation (each "numeral" represents 4b)
@@ first 6 manu,last 6 ID
@ each interface on LAN has unique 48b MAC addr & locally unique 32b IP addr
@ Admin by IEEE
@ Manufacturer buys portion of MAC addr space (to assure unique) 
@ Flat,portable != IP

^ General
@ Link-lay nodes connect wired/wireless
@ Frame:Node-Link-Node
Each node can diff pro
@ Link types:
point-to-point:H-H,H-S
shared wired/wireless

^ Ethernet 802.3
dominant wired LAN technology:
@ link-lay&phys-lay
@ first widely used LAN technology
@ simpler,cheap>Token Ring LAN,ATM
@ kept up with speed race: 10 Mbps-400 Gbps
@ single chip, multiple speeds
@ bus: popular through mid 90s
switched: prevails today
active link-layer 2 switch in center
each spoke runs a (separate) Ethernet protocol (nodes do not collide with each other)
@ connectionless: no handshaking between sending and receiving NICs
@ unreliable: receiving NIC doesn't send ACKs or NAKs to sending NIC
data in dropped frames recovered only if initial sender uses higher layer rdt (e.g., TCP),
otherwise dropped data lost
<Ethernet 10BASE-T>

^ VLANs
@ Def:switch support VLAN config to define multiple virtual LANS
over single physical LAN infrastructure
@ Use when LAN sizes scale, users change point of attach
1 single broadcast domain:
@@ scaling:all lay-2 broadcast traffic(ARP,*DHCP*,unknown MAC) must cross entire LAN
@@ efficiency,security,privacy issues
2 admin issues:physically attached to EE switch,but logically attached to CS switch