Header/Format
^ UDP seg:
16 src port
16 dst port
16 length (V header)
16 checksum
32 payload

^ TCP seg:
32 src port,dst port
32 sequence num
byte stream num of first byte in segment data
32 ack num
@@ seq # of next byte expected from other side
@@ cumulative ACK
16:
headlen
X used
C
E(congestion noti)
U
A(A bit)
P
R,S,F(RST,SYN,FIN:connect manage)
16 receive window(flow control:# bytes receiver willing to accept)
16 (inet)checksum
16 Urg data pointer
32 options(variable length)
32 application data(variable length,sent by app-lay to TCP socket)

^ IP Datagram 32
32~ ver:IP protocol version number
head len(byte)
type of service:diffserv (0:5);ECN (6:7)
len(byte)
[Fragment]
16 identifier
16~ flgs:DF;MF all 1 except last
fragment offset
16~ TTL
upper layer:protocol(TCP=6,UDP=17)
16 head checksum
32 src IP
32 dst IP
32 (options):timestamp,record route taken;Up to 40byte
32 payload data (variable length, typically a TCP or UDP segment)
@ Maximum length: 64K bytes
Typically: 1500 bytes or less
(Include data)

^^ Overhead
@ 20 bytes of TCP
(8 bytes of UDP)
@ 20 bytes of IP
@ = 40 bytes + app layer overhead for TCP+IP

^^ IPv6 32
(smaller<IPv4)
32~ ver
pri
flow label:identify datagrams same flow
32~ payload len
next hdr
hop limit
128 src addr
128 dst addr
32 payload

@ no checksum (to speed processing at routers)
@ no fragmentation/reassembly
@ no options (available as upper-layer, next-header protocol at router)

^ ICMP IP packet
@ IP head:Src,Dst,TTL..;Pro=1
@ ICMP MSG 32:
8Type
8Code
16Checksum
32Unused
32Data

^ Ethernet frame:preamble,MAC *dst*(6b),src(6b),type,payload,CRC
@ preamble:synchronize receiver,sender clock rates;
7 bytes of 10101010 followed by 1 byte of 10101011
@ type: indicates higher layer protocol
mostly IP but others possible, e.g., Novell IPX, AppleTalk
used to demultiplex up at receiver
@ CRC: cyclic redundancy check at receiver
error detected: frame is dropped

^ Switch
@ preamble 7byte
@ _ 1 byte
@ dst 2/6byte,src 2/6byte
@ length 2byte
@ data 46-1500byte
@ FCS 4byte
..........
^ HTTP request message: ASCII
1 req line: method-sp-URL-version-cr-lf
@ method: GET,POST,HEAD, PUT
@ version: HTTP/1.1
@  carriage return, line-feed char
2 header lines: header field name- -val-cr-lf (Name: val) (xn)
@ Connection: keep-alive
3 cr-lf
4 entity body

^ HTTP response message
1 status line: protocol(EX:HTTP/1.1) status code status phrase
@ 200 OK: request succeeded, requested object later in this message
@ 301 Moved Permanently: requested object moved (in Location: field)
@ 400 Bad Request: request msg not understood by s
@ 404 Not Found: requested document not found on this s
@ 505 HTTP Version Not Supported

^ DNS query & reply messages:
16 identification:
.# for query,reply to query uses same #
16 flags:
query or reply;
recursion desired;
recursion available;
reply is authoritative
32 questions (variable # of questions):
name,type fields for a query 
32 answers (variable # of RRs):
RRs in response to query 
32 authority (variable # of RRs):
records for authoritative servers 
32 additional info (variable # of RRs)
                    
^ Mail msg
@ header lines
1 To:
2 From:
3 Subject:
these lines, within the body of the email message area 
(for end users)
different from SMTP MAIL FROM:, RCPT TO: commands!
@ Blank line
@ Body: the message, ASCII characters only