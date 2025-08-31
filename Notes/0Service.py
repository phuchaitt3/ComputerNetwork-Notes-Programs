^ Service classify
@ TCP:1,5,6,7,8,13;X2,3,4,9,10
@ UDP:14;X1,2,3,4,5,6,7,8,9,10->Fast
@ R:14
@ Link-lay:5,11,12,13
@@ /1:wifi EC,retrans
@@ Ethernet:X1,7
@@ Swith:13

^ Transport services
1 data integrity(Xloss-trans/hack)
(reliable data transfer)
2 minimum throughput guarantee
3 timing(low delay)
4 security:encryption, data integrity
5 flow control:pacing between adjacent sending & receiving nodes
@@ receiver controls sender,so sender won't overflow 
receiver's buffer by transmitting too much, too fast
@@ receive window in TCPhead
6 congestion control(app-lay):throttle sender when net overloaded
7 connection-oriented:setup required between c&s processes
8 in-order delivery
9 delay guarantees
10 bandwidth guarantees
14 best-effort

^ Link services
11 error detection/correction
12 half-duplex:one direction at a time
13 full-duplex:bi-directional data flow in same connection

^ Net services
Quality of Service (QoS) Guarantees
[NetArch-ServiceModel-Bandwidth-Loss-Order-Timing]
Inet-besteffort-none-no-no-no
ATM-ConstantBitRate-Constantrate-yes-yes-yes
ATM-AvailableBitRate-Guaranteedmin-no-yes-no
Inet-IntservGuaranteed-yes-yes-yes-yes
Inet-Diffserv-possible-possibly-possibly-no
@ Inet e TCP deal;UDP then app deal

^^ Best effort succes:
@ simplicity has allowed Internet to be widely deployed adopted
@ sufficient bandwidth allows performance of real-time applications
to be good enough for most of the time
@ replicated, application-layer distributed services connecting close to c' networks,
allow services to be provided from multiple locations
@ congestion control of elastic services helps