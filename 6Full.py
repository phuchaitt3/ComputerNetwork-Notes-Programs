^ Full cycle
1 DHCP:connecting laptop get IP, addr of first-hop router, addr of DNS server
+ encap to Ethernet
2 Ethernet frame broad (dst: FFFFFFFFFFFF) on LAN, received at R running DHCP s
3 Thru switch learning
+ demux to app DHCP
4 DHCP ACK with info sent to laptop
..encap-demux
5 no local cache
DNS to get IP gg
6 ARP:DNS query frame need R MAC
ARP query broad
ARP reply
+ Reuse switch table
7 at R,NAT out in
8 IP/MAC thru Rs
src,dst IP unchange
route by dyna
9 DNS s reply IP gg
10 to send HTTP request, client first opens TCP socket to web server 
3-way handshake
11 HTTP request and reply to get web data thru socket