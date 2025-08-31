^ Routing to another subnet:addressing
@ Drop at A,X know B->Default gateway
@ X broadcast thru R to B
@@ (2 networks,ARP only in same network)
@ (if A X MAC R,use ARP to ask)
@ IP A->B,MAC A->RI1
@@ [X] IP A->R,where to go at R?
@ (if R X MAC B,use ARP to ask)
@ At R:IP A->B,MAC RI2->B
@ Encap at A+Stack traversal to lay-3 happen at R & B because IP is involved

^ ARP:address resolution protocol
@ *Used in the same subnet*
@ ARP table in each IP node(host,router) on LAN
@ <IP addr;MAC addr;TTL(20min)> in RAM
1 A broadcasts ARP query to all LAN nodes
@@ target B's IP addr to find target MAC
@@ dst MAC FF-FF-FF-FF-FF-FF
@@ ARP query is Etherner frame
2 B replies to A with ARP response(unicast)
@@ target MAC addr=B's
3 A receives B's reply,*adds B entry into its local ARP table*
@ Prob:Others in broadcast can pretend B