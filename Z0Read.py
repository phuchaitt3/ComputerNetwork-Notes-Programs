# General
@ Wireshark: X physical;X preamble+CRC of link-lay
@ EX:R 3-lay->always demux to get datagram then process
@ higher layers rely on&enhance lower layers' services
@ dev control app-lay
OS control all below
@ security considerations in all layers

^ N.o bits
@ Hex 4b
@ IPv4 32b;IPv6 128b
@ MAC 48b
# Error
! IPv4 4 bytes but 32bits,subnet mask bits
! Ex need subnets or need hosts
2^n -2.<-n
2^n.n->
! 4 bit,2^4 subnets,X 4 subnets
! SYNACK always draw
! Check calc for unknown, esp General
@ kilobit != kilobyte
@ Ethernet cable e:Xrelevant cuz the computer is connected to Wi-Fi
@ Dumb:Ask public but choose private

# IP&Subnet
! A,B,C for classful,subnet mask introduced for classless
@ Loopback: 127.0.0.0-127.255.255.255
@ An incorrect subnet mask will prevent the computer from correctly identifying 
its own subnet and effectively communicating with other devices on the same network,
including the gateway, leading to a loss of Internet access.

# Intro
@ ss often in data centers (no manual maintain)
@ Packets: chunks of data
@ Edge hosts X comm direct, thru packet switches (at Rs, switches), happen at net core
@ network-core devices do not run user applications 
@ apps on end systems allows for rapid app dev

# App-lay
^ General
@ lost packet may be retrans by previous node, by source end system, or not at all

^ DNS
! root X go ask, only know TLD
! ask IP, not ask hostname (always resolve hostname)
! no local DNS/DNS dead:PC X inet
unless thru IP
! when host makes DNS query, it is first sent to its local DNS s
@@ Inet X func w/out DNS root name ss
@ DNS core inet func, complex at net edge

# Trans-lay
@ errors (flipped bits)
@ ACK num != ACK bit/A bit
@ connection establishment can add RTT delay->UDP fast
@ trans-lay happen at end system

# Net-lay
^ General
@ R Xknow,send to DG if exist, else drop

^ NAT
@ ipv6: inet card has public IP
@ remember (in *NAT translation table*) every (source IP address, port #)
to (NAT IP address, new port #) translation pair
!! almost every table/cache save everything go thru

^ Fragmentation
@ Reassemble fragment done at net-layer, trans X know
@ Frag happen at each R when needed, but reass at dst host to reduce load on Rs

# Link-lay
! single parity X correct, 2-parity V
! dst addr 1st in Ethernet frame for ARP ask
! if adapter receives frame with matching dst address, or with broad address
(ARP packet), it passes data in frame *to network layer protocol*. Else *discard*.
! ARP:B's MAC not in A's ARP table, so A uses ARP to find B's MAC 
always check cache before ARP query
@@ Even: add paritiy bit so sum is even  
@@ 2 parity only correct 1 bit
@ Link-lay happen at NIC in each host (device or *R*)
@ Link-layer scope = link only (Red line)
@ link layer has responsibility of transferring *datagram* from one node
to *physically adjacent* node over a link
@ link protocols: Ethernet, Wifi
@ encap datagram into frame, adding header, trailer 
@@ trailer is appended after payload, to detect/fix error
@ manage access on shared: cable TV+internet, wifi
@ wireless high error rates
@ receiver detects errors, retransmits, or drops frame
@@ error correction: *without retransmission*
@ shared medium: collision if node receives two or more signals at the same time
@ my lap 2 net car: 1 wifi, 1 ethernet;each with phys addr/MAC