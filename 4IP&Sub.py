IPv4
@ NetID-HostID
@ Static Allocation: Manual config, Used for Servers/small networks
@ Dynamic Allocation: Via protocols, Used for large number of network computers
@ Network Address: NetID bits: unchanged; HostID bits: set to 0
@ Broadcast Address: NetID bits: unchanged; HostID bits: set to 1 (value is 1, not mask 1)
@ Valid host addresses in a network: (2^m)-2 (m: # bits in HostID part)
@ Each byte octet 8b 0-255,sepa by '.'
    
^ Subnet mask
@ Used to define NetID and HostID parts in IPv4 addresses
@ 4 bytes in size
@@ NetID bits are 1
@@ HostID bits are 0

^ Subnetting (or Divide subnet)
@ Borrow initial bits from HostID for NetID
@ Number of subnets = 2^n (n: # borrowed HostID bits)
@ Purpose: Reduce nodes per net, more targeted traffic -> Addresses classful limitations
@ Planning: # subnets to divide, # nodes per subnet
..........
^ IPv6
@ IPv4 address space would be completely allocated
@ additional motivation:
speed processing/forwarding: 40-byte fixed length header
enable different network-layer treatment of flows
@ tunnel:IPv6 datagram carried as payload in IPv4 datagram among IPv4 R
used extensively in other contexts (4G/5G)
@ Ex:2001:0db8:85a3:0000:0000:8a2e:0370:7334
32hex*4b=128

^ CIDR:Classless InterDomain Routing
subnet portion of address of arbitrary length
address format: a.b.c.d/x, where x is # bits in subnet portion of address

^ Subnet ex
172.96.112.4/19
@ Largest subnet size of 1000 hosts, then 500 hosts, then 100 hosts.
@ Creating 2 subnets of 1000 hosts
We have: 2^a-2>=1000...
a>=9.97;a=10  
Therefore, at least 10 bits needed for HostID

Host ID before subnetting is 13 bits.  
We can borrow 13-10 = 3 bits [for the subnet ID].  
This allows for the creation of 2^3 = 8 subnets, each supporting 1000 hosts.

@@ Subnet 1 (1000 hosts): 10101100.01100000.01100000.00000000/22  
Subnet Mask: 255.255.252.0  
Network Address: 172.96.96.0/22  
Broadcast Address: 172.96.99.255/22  
Usable IP Range: 172.96.96.1/22 to 172.96.99.254/22

@@ Subnet 2 (1000 hosts): 10101100.01100000.01100100.00000000/22  
Subnet Mask: 255.255.252.0  
Network Address: 172.96.100.0/22  
Broadcast Address: 172.96.103.255/22  
Usable IP Range: 172.96.100.1/22 to 172.96.103.254/22

@ Creating 2 subnets of 500 hosts
@@ Subnet 3 (1000 hosts): 10101100.01100000.01101000.00000000/22

@@ Subnet 3.1 (500 hosts): 10101100.01100000.01101000.00000000/23  
Subnet Mask: 255.255.254.0  
Network Address: 172.96.104.0/23  
Broadcast Address: 172.96.105.255/23  
Usable IP Range: 172.96.104.1/23 to 172.96.105.254/23

@@ Subnet 3.2 (500 hosts): 10101100.01100000.01101010.00000000/23  
Subnet Mask: 255.255.254.0  
Network Address: 172.96.106.0/23  
Broadcast Address: 172.96.107.255/23  
Usable IP Range: 172.96.106.1/23 to 172.96.107.254/23

@ Creating 1 subnet of 100 hosts
(We will use an available 1000-host subnet, for example, Subnet 4, and further subdivide it.)
@@ Subnet 4 (1000 hosts): 10101100.01100000.01101100.00000000/22

We have: 2^b-2=100  
..At least 7 bits are needed for the host ID.

@@ Subnet 4.1 (100 hosts): 10101100.01100000.01101100.00000000/25  
Subnet Mask: 255.255.255.128  
Network Address: 172.96.108.0/25  
Broadcast Address: 172.96.108.127/25  
Usable IP Range: 172.96.108.1/25 to 172.96.108.126/25