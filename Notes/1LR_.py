^ 4 packet delay
@ dproc:nodal processing:
check bit errors
determine output link
typically < msec
@ dqueue:
time waiting at output link for transmission
depends on congestion level of router
@ dtrans:L/R
L packet length(b)
R link transmission rate(bps)
@ dprop:d/s
d len of phys links
s propagation speed(~2x10^8m/sec)
..........
^ dqueue
@ a: average packet arrival rate
@ La/R~0: avg. queueing delay small
@ La/R -> 1:large
@ La/R > 1: more work arriving than serviced
average delay infinite

^ H sends packets of data
@ takes application message
@ breaks into smaller chunks,known as packets,of length L bits
@ trans packet into access net at trans rate R
=link transmission rate/capacity/bandwidth