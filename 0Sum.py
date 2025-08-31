^ TCP/IP model
5 App-msg:DHCP,DNS,HTTP,SMTP&IMAP/POP,SNMP,FTP
4 Trans-seg:src,dst port
TCP/UDP
Socket
Process comm

3 Net-datagram:IP src-dst;Router
Host comm
@ Data plane(Hardw):
Forwarding(Routing table)
+ NAT
@ Control plane(Softw):
@@ Trad routN(Alg):
% static
% dynamic(Link state,Distance vector)
@@ SDN:software-defined networking
implemented in (remote)s's

2 Link-frame:src,dst MAC;Switch
@ EDC:
@@ ParityCheck:
1 Parity(O/E):ED when e bits O;X EC
2 2-dim parity(O/E):correct 1b
3 Hamming code:EC1b;ED2b;faster 2-dim
@@ CRC
@ MAC protocols:
@@ Channel partition:TDMA,FDMA,CDMA
@@ Random access:dyna
% ALOHA,Slotted ALOHA,Pure ALOHA
% CSMA,CSMA/CD Eth,CSMA/CA 802.11
@@ Taking turn:
% polling:Bluetooth
% token pass:FDDI,token ring
@ Ethernet,Wifi,PPP

1 Phys:bits on the wire
..........
^ ISO/OSI
application
presentation
session
transport
network
link
physical
@ present:allow applications to interpret meaning of data,
encryption,compression,machine-specific conventions
@ session: synchronization, checkpointing, recovery of data exchange
@ Missing services of 2, if needed, must be implemented in application

^ VS
^^ Layer 4: Transport Layer
@ Provides reliable end-to-end data transfer and EC between processes on diff hosts.
@ Responsible for flow control and error checking.
^^ Layer 3: Network Layer
@ Path determination & logical addr.Packets from src to dst across multiple networks.
@ Figure out the best path for data to travel through the internetwork. 
^^ Layer 2: Data Link Layer
@ Reliable node-to-node data transfer.Physical addr & ED on a single physical link.
^^ Layer 1: Physical Layer
@ Transmits raw bits over a physical medium.
@ Voltages, pin layouts, cable types, and radio frequencies.

^ Why layer
dealing with complex systems:
@ explicit structure allows identification, relationship of complex system's pieces
layered reference model for discussion
@ modularization eases maintenance, updating of system
change in layer's service implementation: transparent to rest of system
e.g., change in gate procedure doesn't affect rest of system