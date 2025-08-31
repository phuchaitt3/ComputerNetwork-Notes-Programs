^ MSS,MTU
@ MSS (Maximum Segment Size) is the maximum size of the actual data part (payload)
that a device can receive in a single TCP segment,not including the TCP & IP headers.
MSS is determined at the Transport Layer. 
MSS value is agreed upon by both sides during the TCP three-way handshake.
@ MTU (Maximum Transmission Unit) is the maximum size of a complete packet,
including both header & data (payload), that can be transmitted over a network link.
MTU is determined at the Network Layer. 
Most Ethernet networks have a default MTU of 1500 bytes. 
If a packet>network's MTU value, it will be fragmented into smaller packets.
@ MSS=MTU-(IP Header Size)-(TCP Header Size)=1500-20-20=1460

^^ MSS ex
TCP on host A sends a 10KB (1K = 1000B) message to host B. 
The connection has been established, A's MSS is 500 bytes, 
A's current sequence number is 50
@ Host A will divide the message into 20 segments (10000 / 500 = 20).
@ Segment 1: 50
@ Segment 2: 550..

^^ Convert ex
Packet contains a 2000-byte TCP segment [TCP header + data].
20 bytes for IP header.
@ IP packet = IP header + Payload (TCP segment) = 20 + 2000 = 2020 bytes
Max payload of fragment: 1500 (MTU) - 20 (IP Header) = 1480 bytes.
(Each fragment has a 20-byte IP header overhead.)