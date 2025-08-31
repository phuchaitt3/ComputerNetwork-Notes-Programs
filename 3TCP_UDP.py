^ UDP: User Datagram Protocol
@ best-effort,no frills,bare bones
->lost,out-of-order
@ each UDP segment handled independently of others

^^ pros:
1 reduce RTT delay
2 simple
XConnection
XFlow control
3 small head
4 no congestion control
5 Fast
UDP can blast away as fast as desired
can function in the face of congestion
+ can function when network service is compromised
+ helps with reliability (checksum)

^^ UDP use
1 streaming multimedia apps (loss tolerant, rate sensitive)
2 DNS
3 SNMP:monitor net infra
4 HTTP/3
build additional functionality on top of UDP in app-lay
Ex if reliable transfer needed over UDP (e.g., HTTP/3):
add needed reliability at application layer
add congestion control at application layer
5 TFTP
----------
^ TCP: Transmission Control Protocol
@ point-to-point:1 sender, 1 receiver
@ MSS
@ cumulative ACKs
@ pipelining:TCP congestion and flow control set window size
@ Q:how receiver handles out-of- order segments
A:TCP spec X say,up to implementor

^ App-TCP/UDP
@ Table:app-app protocol-trans protocol
@ file-FTP-TCP
@ email-SMTP,IMAP-TCP
@ web doc-HTTP-TCP
@ games-WOW/FPS(prop)-TCP/UDP
@ telephony-SIP/RTP/prop-TCP/UDP
@ audio/video-HTTP/DASH-TCP/UDP
..........
^ TCP fast retransmit
@ if sender receives 3 additional ACKs for same data (triple duplicate ACKs),
resend unACKed segment with smallest seq #
@@ likely that unACKed segment lost,Xwait for timeout

Ex
@ send 5: 1 seq92 8, 2 seq100 20..
ack100 for 1st recv
seq100 lost->Xack120
@ C recv ack100 x3
Re seq100

^ Securing TCP
@ Vanilla TCP & UDP sockets:
no encryption
cleartext passwords sent into socket traverse Internet
@ Transport Layer Security (TLS)
provides encrypted TCP connections
data integrity
end-point authentication
@ TLS implemented in app-lay
apps use TLS libraries, that use TCP in turn
cleartext sent into socket traverse Internet encrypted

^ TCP round trip time, timeout
Q:how to set TCP timeout value?
longer than RTT, but RTT varies!
too short: premature timeout,unnecessary retrans
too long: slow reaction to segment loss

Q:how to estimate RTT?
@ SampleRTT:measured time from segment transmission until ACK receipt
ignore retrans
@ SampleRTT will vary,want estimated RTT smoother
average several recent measurements,X just current SampleRTT