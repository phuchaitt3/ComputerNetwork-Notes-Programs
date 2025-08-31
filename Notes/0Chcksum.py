Checksum
! ==:likely no e
@ Weak protection:even bit error
@ Lay:trans,net,link(strongest)
@ Inet checksum:trans-seg
@ UDP seg+UDP header fields+IP addr) as 16-bit int
@ used in rdt2.0&rdt3.0&TCP head

^ Ex
Break 32b into 16b's
_1110011001100110
_1101010101010101
11011101110111011
wraparound
1011101110111100
@ checksum:
0100010001000011

@ Recv1
check if computed checksum==checksum field value
@ Recv2
Recv Data1
Recv Data2
Checksum
---
1111111111111111
(1's complement sum:wraparound)