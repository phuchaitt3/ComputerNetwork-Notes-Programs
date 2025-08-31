NAT
^ Diagram:
1 H - inet
2 NAT out E,new # - inet
3 inet - NAT
4 inet - H
@ Outgoing datagrams: replace (source IP address, port #) of every
outgoing datagram to (NAT IP address, new port #))
@ remember (in *NAT translation table*) every (source IP address, port #)
to (NAT IP address, new port #) translation pair

^ Advantages:
@ one IP addr from provider ISP for all devices 
@ can change addr of host in local w/out notifying outside
@ can change ISP w/out change local addr
@ security:devices local X directly addressable by outside
@ solve shortage for demand of IPv4

^ Controversy:
@ routers should only process up to layer 3
@ port # (lay-2) manipulation by lay-3
@ addr shortage should be solved by IPv6
@ c wants to connect to s behind NAT?
@ but NAT is here to stay:extensively used in home & institutional nets,4G/5G

^ Class
1 Static
Fixed: 1 local IP maps to 1 global IP
Outside can actively connect inside
2 Dynamic
n local IPs map to m global IPs
NAT:chooses an unused global IP for NAT
Outside Xconnect inside
3 Overloading
n local IPs map to 1 global IP
NAT:<local IP, local port> maps to <global IP, global port>
Outside Xconnect inside
4 Overlapping
Fixed:<local IP, port> maps to <global IP, port>
Outside can actively connect inside
Use:publish internal services