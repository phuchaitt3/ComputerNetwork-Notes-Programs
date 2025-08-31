HTTP: hypertext transfer protocol
@ s port 80
https 443
@ use TCP:
1 c initiates TCP connection (creates socket) to s, port 80
2 s accepts TCP connection, notifying c
3 HTTP messages exchanged between browser and Web s
4 TCP connection closed
@ open protocol
@ web documents,audio/video
@ stateless: s X information past c reqs
@@ state complex: past history+consistency when crash

^ Non-persistent 1.0:
@ connection closed after s respond (2 arrows from s)
@ response time=2RTT+file trans time

^ Persistent 1.1:
@ s leaves connection open after sending response
avoid OS overhead of 2 RTT each time
@ subsequent HTTP messages between same c/s sent over open connection
@ c sends requests as soon as it encounters a referenced object
@ connect RTT+n*(RTT+trans time)

^ HTTP/2
(Current standard)
Key goal: decreased delay in multi-object HTTP requests
@ HTTP/1.1 cons:
@@ server responds in-order (FCFS: first-come-first-served scheduling) to GET requests
small object wait for transmission (head-of- line (HOL) blocking) behind large object(s)
@@ loss recovery (retransmitting lost TCP segments) stalls object transmission
@ increased flexibility at server in sending objects to client:
@@ methods, status codes, most header fields unchanged from HTTP 1.1
@@ trans order based on client-specified object priority (not necessarily FCFS)
@@ push unrequested objects to client
@@ divide objects into frames, schedule frames to mitigate HOL blocking
frame transmission interleaved
Ex: small before big to reduce HOL

^ HTTP/3
@ HTTP/2 single TCP connection: recovery from packet loss still stalls all object trans
@@ HTTP 1.1:browsers have incentive to open multiple parallel TCP connections 
to reduce stalling, increase overall throughput
@ no security over vanilla TCP connection
->HTTP/3: adds sec, per object error- & congestion- control (more pipelining) over UDP
@ more on HTTP/3 in transport layer
