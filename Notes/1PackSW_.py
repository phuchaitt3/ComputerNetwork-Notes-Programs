^ VS
@ packet switching allows more users to use network!
FCFS
max capa
rare a lot active same time

@ PSW great for bursty data-sometimes has data to send, but at other times not
resource sharing
simpler, no call setup
@ excessive congestion possible:packet delay and loss due to buffer overflow
Protocols needed for reliable data transfer, congestion control
@ How provide circuit-like behavior?
bandwidth guarantees traditionally used for audio/video apps

^ packet-switching:
hosts break app-lay msg into packets
@ forward packets from one R to the next, across links on path from src to dst
@ each packet transmitted at full link capacity
@ used for inet

^^ store-and-forward
@ Transmission delay:L/R sec to trans(push out) L-bit packet into link at R bps
@ Store and forward: entire packet must arrive at R before trans on next link
@ End-end delay: 2L/R (above), assuming 0 dprop

^ circuit switching
end-end resources reserved for call between src and dst
@ dedicated resources: no sharing
circuit-like (guaranteed) performance
@ circuit segment idle if not used by call (no sharing)
@ commonly used in traditional telephone networks

^^ Frequency Division Multiplexing (FDM)
@ optical, electromagnetic frequencies divided into (narrow) frequency bands
@ each call allocated its own band, can transmit at max rate of that narrow band
^^ Time Division Multiplexing (TDM)
@ time divided into slots,each call allocated periodic slot(s)
@ can trans at max rate of (wider) frequency band, but only during its time slot(s)