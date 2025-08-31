@ ACK num:seq# of next expected byte

^ ACK-SYN-FIN
Table:ACK-SYN-FIN-PayloadLen-SeqNum-AckNum
1 >010-0-[500]-0
2 <110-0-Rand600-*501*
3 >100-0-501-*601*

4 >100-50-501-601
5 <100-0-601-551
6 >100-100-551-601
7 <100-0-601-651

(ESTAB C+S requirement)
clientSocket.close()
C X send
8 >001-0-x=2000-3000
@@ The last data byte the Client sent had sequence number 1999.
@@ The last data byte the Server sent had sequence number 2999.
C FINWAIT1
->S CLOSEWAIT
9 <100-0-3000-*2001*
(Half-closed)
<-C FINWAIT2:wait for S close
(S can send data)
10 <101-0-y=3000-2001
<- C TIMEDWAIT 2x max segment lifetime CLOSED
11 >100-0-2001-*3001*
-> S CLOSED

^ Cumulative ACK
^^ Ex1
@ Send seq92,8bytes
Send seq100,20bytes
@ C timeout seq92 before 2 acks back
Re seq92,8bytes
@ S ack 120,X100

^^ Ex2
@ S ack100,ack120
but Xack100
@ C still seq120
ack120 cover ack100

^ Close TCP
@ client, server each close their side of connection
send TCP segment with FIN bit = 1
@ respond to received FIN with ACK
on receiving FIN, ACK can be combined with own FIN
@ simultaneous FIN exchanges can be handled
..........
<TCP retrans>

^ rdt3.0: channels with errors and loss
[Stop&wait]
@ channel can also lose packets (data, ACKs)
checksum, sequence, ACKs,retrans will be of help but not quite enough
@ A:sender waits amount of time for ACK
retransmits if no ACK received in this time 
@ rdt 3.0 protocol performance stinks
@ If pkt (or ACK) just delayed (not lost)
retransmission will be duplicate, but seq handles
@@ Ex1 pkt loss:
1 send pkt1[X]
(loss->Xack)
2 After timeout,resend pkt1
3 Recv pkt1,send ack1
@@ Ex2 ack loss:
1 S recv pkt1
2 S'ack1 loss
3 Timeout,C resend pkt1
4 S detect duplicate(know ack loss)
Resend ack1
@@ Ex3 premature timeout/delayed ACK:
1 Send pkt1
2 Recv,ack1
3 Early timeout,resend pkt1
4 Dup pkt1,resend ack1
4 C recv 1st ack1
Send pkt2
5 Recv 2nd ack1
Ignore

^^ Utilization
fraction of time sender busy sending
u_sender=(L/R)/(RTT+L/R)
@ rdt3.0 stop&wait performance stinks

^^ rdt3.0: pipelined protocols operation
@ pipelining: sender allows multiple, in-flight, yet-to-be-acknowledged packets
(Send multiple at once,not 1&wait)
range of sequence numbers must be increased
buffering at sender and/or receiver
@ increased utilization