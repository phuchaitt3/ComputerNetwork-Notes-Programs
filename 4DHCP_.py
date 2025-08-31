GetIP
^! DHCP 4 steps overview:
Discover-Offer-Req-Ack
1 host broadcasts DHCP discover msg [optional]
Broad:Is there DHCP server?
2 DHCP server responds with DHCP offer msg [optional]
Broad:an IP can use
3 host requests IP address: DHCP request msg
Broad:I want this IP
4 DHCP server sends address: DHCP ack msg
Broad:OK

^! More detail:
@ DHCP REQUEST msg encap in UDP, encap in IP, encap in Ethernet
@ Ethernet frame broad (dst:FFFFFFFFFFFF) on LAN,received at R running DHCP server
Ethernet de-mux'ed..app-lay
DHCP ACK w/ IP&1,2
encap-demux to client

1Q: How does a host get IP address within its network (host part of address)?
2Q: How does a network get IP address for itself (network part of address)?

^ 1Q:
1 hard-coded by sysadmin in config file
2 DHCP: Dynamic Host Configuration Protocol: 
host dyna obtains IP from net s when it joins net
"plug-and-play"
! DHCP server co-located in router/separate;serving all subnets router attached
1 can renew its lease on address in use
2 allows reuse of addresses (only hold address while connected/on)
3 support for mobile users who join/leave network
! more than IP:
1 address of first-hop router for client(default gateway)
2 name & IP address of DNS sever
3 network mask
@ UDP port:
67 DHCP server
68 DHCP client

^ 2Q:
@ A:allocated portion of its provider ISP's address space
@ how ISP get block of addresses?
ICANN: Internet Corporation for Assigned  Names & Numbers
@ are there enough 32-bit IP addresses? 
ICANN allocated last chunk of IPv4 addresses to RRs in 2011 
NAT (next) helps IPv4 address space exhaustion
IPv6 has 128-bit address space