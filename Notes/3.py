^ Socket
@ P sends/receives msg to/from its socket
@ sending P shoves msg out door
relies on trans infra on other side of door 
to deliver msg to socket at recv P
! 2 sockets involved: one on each side

^^ Master socket
@ Client go to master socket,then master sock create designated sock for connection
@ n+1 master sock
1 SocketA(A,3333,B,8888) find
MasterSocket(_,_,B,8888)->SocketA(A,3333,B,8888)
2 SocketA(A,3333,B,8888) find
SocketA(A,3333,B,8888)

^ Multiplexing/demultiplexing
! Multiplexing/demultiplexing happen at all layers
@ multiplexing(Don kenh) as sender:
handle data from multiple sockets(app->), add transport header
(later used for demultiplexing)
@ demultiplexing(Phan kenh) as receiver:
use header info to deliver received segments to correct socket(->app)
(host uses IP & port to direct segment to appropriate socket)

^^ Connectionless demultiplexing-UDP
IP/UDP datagrams with same *dst port*, but different src IP and/or source port
will be directed to same socket at receiving host
^^ Connection-oriented demultiplexing
@ TCP socket identified by 4-tuple:src-dst IP/port
demux:use 4-tuple to direct segment to appropriate socket
@ server may support many simultaneous TCP sockets:
each socket identified by its own 4-tuple
each socket associated with a different connecting client
<Socket>
..........
^ Process
@ =program running within a host
1 within same host, two P comm using 
inter-process comm (defined by OS)
2 diff hosts: exchange msg
@ 1 app:>=1 P
@ every c & s is P
<c,s P>
@ P identifier:
many Ps on same H
->identifier includes IP for H and port for P on H. 