[1] LLC (Logical Link Control)
@ Flow control
@ Error check
@ Noti for recv

[2] Multiple access protocols
@ distributed algorithm that determines how nodes share channel
@@ i.e.,determine when node can transmit 
@@ comm abt channel sharing must use channel itself! 
@@ No out-of-b& channel for coordination

^ VS
@ CP:@@share channel efficiently and fairly at high load
@@ inefficient at low load: delay in channel access, 
1/N bandwidth allocated even if only 1 active node!
@ random access MAC protocols
@@ efficient at low load: single node can fully utilize channel
@@ high load: collision overhead
@ taking turns: look for best of both worlds!
..........
^ Channel partitioning:
@ Divide channel into smaller "pieces" (time slots,frequency,code)
@ allocate piece to node for exclusive use
@ no collision because reserved resources
@ bandwidth/N

^^ TDMA: time division multiple access
@ access to channel in "rounds"
@ each station gets fixed length slot(len=packet transmission time) in each round
@ unused slots go idle
@ example: 6-station LAN(6-slot frames)

^^ FDMA: frequency division multiple access
@ channel spectrum divided into frequency bands
@ each station assigned fixed frequency band
@ unused transmission time in frequency bands go idle 

^^ CDMA:Code Division Multiple Access
@ Each node possesses a unique code.
@ Sender encodes the data using its own code prior to transmission. 
@ The receiver must be aware of the sender's code to decode the data.
@ One data bit is encoded into M bits.
@ Trans Chan divided into time slots, each encoded bit transmitted w/in a slot.
..........
^ Random access:Allow & recover from collisions
@ when node has packet to send:
@@ transmit at full channel data rate R
@@ no a priori coordination among nodes
@ collision:>=2 transmitting nodes
@ specifies how to:
@@ detect collisions 
@@ recover from collisions:delayed retransmissions,etc

^ CSMA(carrier sense multiple access)
^^ Ethernet CSMA/CD algorithm
@ Already in NIC
1 Ethernet receives datagram from network layer, creates frame
2 If Ethernet senses channel:
@@ if idle: start frame transmission.
@@ if busy: wait until channel idle, then transmit
3 If entire frame transmitted without collision - done
4 If another transmission detected while sending: abort, send jam signal
5 After aborting, enter binary (exponential) backoff:
@@ after mth collision, chooses K at random from {0,1,2,.., 2m-1}. 
Ethernet waits K*512 bit times, returns to Step 2
@@ more collisions: longer backoff interval
@ Eval:
Node equal rights
High cost
Acceptable speed with few nodes
No priority

^^ CSMA/CD: CSMA w/ collision detection
@ collisions detected within short time
@ colliding transmissions aborted,reducing channel wastage
@ collision detection easy in wired,difficult w/ wireless
^^^ CSMA: collisions
@ collision: entire packet transmission time wasted(caro)
@ distance & propagation delay play role in in determining collision probability
@ sol:transmission aborted on collision detection
+ coordinated random backoff time

^^ simple CSMA: listen before transmit:
@ if channel sensed idle: transmit entire frame
@ if channel sensed busy: defer transmission

^ ALOHA
^^ ALOHA (Family Term):multiple users share a common comm channel & transmit data without prior coordination. 
@ Rely ACKs & retrans after random back-off periods.
@ Decentralized,contention-based.
^^ Pure ALOHA: nodes transmit data whenever,w/out checking if channel free. 
@ If collision,data lost,retransmit after a random delay.
^^ Slotted ALOHA: divides time into slots. 
@ Nodes only allowed to begin trans at begin of a slot,require sync
@ If collision,retrans with prob p
..........
^ Taking turn:nodes take turns,but nodes with more to send can take longer turns
^^ polling:
@ centralized controller "invites" other nodes to transmit in turn
@ typically used with "dumb" devices
@ concerns:
@@ polling overhead(always ask)
@@ latency
@@ single point of failure (master)
@ Bluetooth uses polling
^^ token passing:
@ control token message explicitly passed from one node to next, sequentially
@ transmit while holding token
@ concerns:
@@ token overhead
@@ latency
@@ single point of failure (token)