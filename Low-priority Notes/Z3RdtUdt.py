The characteristics of an unreliable transmission medium
determine the complexity of a reliable transmission protocol.
@ Reliable Data Transfer Protocol
RDT 1.0
RDT 2.0, RDT 2.1, RDT 2.2
RDT 3.0
@ Pipelining
Go-back-N
Selective Repeat

^ rdt1.0: reliable transfer over a reliable channel
underlying channel perfectly reliable
no bit errors
no loss of packets
@ send-recv

^ rdt2.0: channel with bit errors
@ checksum to detect e 
@ how to recover?
1 ACKs: receiver explicitly tells sender that pkt received OK
2 negative NAKs: recv explicitly tells sender that pkt had e
3 sender retransmits pkt on receipt of NAK
! stop&wait:sender sends 1 packet,then waits for recv response

^^ Fatal flaw
what happens if ACK/NAK corrupted?
@ sender Xknow what happened at receiver!
@ Xretransmit: possible duplicate
@ handling duplicates:
1 sender retransmits current pkt if ACK/NAK corrupted
2 sender adds sequence number to each pkt
3 receiver discards duplicate pkt

^ rdt2.1
sender:
@ seq # added to pkt
@ two seq. #s (0,1) will suffice.Why?
@ must check if received ACK/NAK corrupted
@ twice as many states
state must remember whether expected pkt should have seq # of 0 or 1

receiver:
@ must check if received packet is duplicate
state indicates whether 0 or 1 is expected pkt seq #
@ note: receiver can not know if its last ACK/NAK received OK at sender

^ rdt2.2 NAK-free protocol
@ same functionality as rdt2.1, using ACKs only
@ instead of NAK, receiver sends ACK for last pkt received OK
receiver must explicitly include seq # of pkt being ACKed
@ duplicate ACK at sender results in same action as NAK:
retransmit current pkt
! TCP uses this approach to be NAK-free

^ rdt3.0: channels with errors and loss
<SYNFIN>
-----
Pipeline
^ Go-Back-N: 
^^ sender
@ sender:window of up to N,consecutive transmitted but unACKed pkts
k-bit seq # in pkt header
@ cumulative ACK: ACK(n): ACKs all packets up to, including seq # n
on receiving ACK(n): move window forward to begin at n+1
@ timer for oldest in-flight packet
@ timeout(n): retransmit packet n and all higher seq # packets in window
^^ Recv
@ ACK-only: always send ACK for correctly-received packet so far,
with highest in-order seq #
@@ may generate duplicate ACKs
@@ need only remember rcv_base
@ on receipt of out-of-order packet:
can discard (Xbuffer) or buffer: an implementation decision.
Re-ACK pkt with highest in-order seq #

^ Selective repeat
@ receiver individually ACKs all correctly received packets
buffers packets, as needed, for in-order delivery to upper layer
@ sender:
1 maintains (conceptually) a timer for each unACKed pkt
2 timeout: retransmits single unACKed packet  associated with timeout
3 maintains (conceptually) window over N consecutive seq #s
4 limits pipelined, in flight packets to be within this window
^^ sender 
@ data from above:
if next available seq # in window, send packet
@ timeout(n):
resend packet n, restart timer
@ ACK(n) in [sendbase,sendbase+N-1]:
mark packet n as received
if n smallest unACKed packet, advance window base to next unACKed seq #
^^ recv 
@ packet n in [rcvbase, rcvbase+N-1]
1 send ACK(n)
2 out-of-order: buffer
3 in-order: deliver (also deliver buffered, in-order packets), 
advance window to next not-yet- received packet
@ packet n in [rcvbase-N,rcvbase-1]
ACK(n)
@ otherwise:
ignore

^^ Selective repeat: a dilemma
