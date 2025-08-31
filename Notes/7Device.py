^ VS  
Connect multiple computers in 1 Net: SW, Hub, Bridge  
Connect multiple Nets: Router  
Transmit via phone: Modem  
Extend the cable: Repeater  
Set up a wireless network: AP

1 Device that expands the collision domain:  
Repeater; Hub;..  
2 Device that separates the collision domain  
Switch; Bridge  
3 Device that separates the broadcast domain  
Router; Switch(VLAN)

^ Collision/Broad domain  
^^ Collision domain: is a domain where collisions are likely to occur  
@ Is a shared domain  
@ Two segments belong to the same collision domain if they cause a collision  
when simultaneously sending data down the transmission line  
^^ Broadcast domain: is a domain that receives broadcast packets  
@ Consists of multiple collision domains (1-n)  
@ Collision domain A & B belong same broadcast domain if the network nodes in  
collision domain B receive a broadcast packet from a node in collision domain A

^ Switch  
Is a multi-port bridge  
Supports full-duplex  
Maintains a CAM (Content Addressable Memory) table

Functions:  
@ Learn MAC addresses (self-learning)  
@ Filtering/Forwarding  
@ Loop avoidance  
Switching modes:  
@ Store-and-forward  
Reads the entire content of the packet  
Ensures accuracy  
@ Cut-through  
Reads the first 14 bytes  
Does not detect corrupted packets  
@ Fragment-free  
Reads a part of the packet  
<VLAN>

^ NIC Network Interface Card  
Converts computer signals into signals on the transmission medium and vice versa  
Provides a physical connection to the transmission medium

^ R  
Functions:  
@ Connects different logical networks.  
@ Uses logical addresses (IP) to process packets  
<Routing, Forwarding>

^ General  
Function  
@ Support network access  
NIC  
@ Used to segment or extend the network  
Router  
Switch, Bridge, hub, repeater, gateway  
@ Used for remote access  
Modem, ADSL modem

@ Other-lay: NIC, access point

^ MODEM = MOdulate and DEModulate  
Is a device that allows computers to communicate with each other over the telephone network  
Function:  
@ Modulate: converts digital signals from the computer  
into analog signals on the telephone line.  
@ Demodulate: converts analog signals  
on the telephone line into digital signals on the computer

^ Repeater  
A repeater is a network device that connects 2 network branches  
@ receives a signal on one network branch  
@ amplifies the signal (without processing the content)  
@ transmits it to the other network branch  
@ The number of repeaters in a LAN is limited

^ Hub  
Is a network device that allows for the concentration of network cables  
A signal entering one port of the Hub will be sent out to all other ports  
Each port is a shared link  
1 Passive hub:  
Does not amplify the signal  
2 Active Hub  
Amplifies the signal  
Like a multi-port repeater  
3 Intelligent Hub  
Is an active hub  
Switching: sends the signal to the correct port of the receiving machine

^ Repeater & Hub  
Function: Regenerate network signals and transmit network signals  
to the remaining network segments  
Characteristics:  
@ Cannot connect different segments  
Different network paths  
Different media access methods  
using different transmission media  
@ Cannot recognize packets  
@ Does not allow for network traffic reduction  
@ Allows for easy network expansion

^ Bridge  
Is a network device that allows the connection of 2 physical network branches  
@ Function: selectively forwards packets to the network branch containing the receiving station.  
@ Maintains an address table  
MAC-Port  
initialized and maintained automatically or manually  
@ If the receiving station is on the same segment as the sending station, the packet is discarded;  
otherwise, the packet is forwarded to the destination segment

Characteristics:  
@ Allows for the extension of the same logical network with different cabling types  
@ Segments a network into multiple parts to reduce network traffic.  
@ Slower than a repeater because it has to process packets  
@ Does not have the ability to find the optimal path in case of multiple paths.  
@ More expensive than a repeater

^ Access Point  
Is a device that allows devices to access a wireless network  
@ Acts as a hub  
Components:  
1 Receiver: receives radio signals and converts them into network signals  
2 Transmitter: converts network signals into radio signals  
@ Nowadays, some APs also integrate the functions of a Router
@ Wifi wireless AP, Base station