^ Static
A 7.2-E0 R1 E1-E1 R2 E0-D 8.2
(Beware drop places)
(2-way)
1 A DefaultGateway:E0 R1 IP
@ Dst Xknow->DG
2 (Dst net-Out I-Nxt hop)
+ (Cost:Hop count;Delay;Bandwidth)
R1:8.0-E1-E1 R2 IP
3 R2 know D
4 [X]D DG:E0 R2 IP
@ Dst Xknow->DG
5 R2:7.0-E1-E1 R1 IP
6 R1 know A

@ Inet:DstNet 0.0.0.0- -I IP Box[..]

^ Dynamic
N3-R1-N4-R2-N2-R3-N1

1 R1 knows about N3 & N4.
R2 knows about N4 & N2.
R3 knows about N2 & N1.

2 Comm w/ immediate neighbors:
R1 will send a message to R2 saying, "I can reach network N3."
R2 will send messages to R1 & R3. 
@ To R1, it will say, "I can reach network N2." 
@ To R3, it will say, "I can reach network N4."
R3 will send a message to R2 saying, "I can reach network N1."

3 Not only directly connected , but what learned from other Rs:
R2 will now tell R1, "I can reach N1 via R3."
R2 will also tell R3, "I can reach N3 via R1."