^ Ethernet 10BaseT
Speed-TransType-CableType
Table-Standard-Topology-Medium-MaxLen-Trans
[10Mbps]
10BASE5 Bus Thick coaxial cable 500m Half-duplex
10BASE2 Bus Thin coaxial cable 185m Half-duplex
10BASE-T Star CAT3 UTP 100m Half/Full- duplex
[100Mbps]
100BASE-TX _ CAT5 UTP-100m
100BASE-FX _ Multi-mode fibre (MMF) 62.5/125-412m
[Gbps]
1000BASE-SX Fiber optics 550 m
1000BASE-LX Fiber optics 5000 m
1000BASE-CX STP 25 m
1000BASE-T Cat 5 UTP 100 m

^ Table  
Medium Cost Speed Atten Interfere Security  
UTP Low 1-100M High High Low  
STP Medium 1-150M High Medium Low  
Coax Medium 1M-1G Medium Medium Low  
Fibre High 10M-2G Low Low High  
Radio Medium 1-10M Varies High Low  
Microwv High 1M-10G Varies High Medium  
Satellite High 1 M-10G Varies High Medium  
Cellular High 9.6-19.2K Low Medium Low

^ Concerns  
1 Cost  
2 Speed  
3 Signal attenuation (gradual degradation)  
4 Interference  
5 Security

^ Coax structure  
@ Two conductors wrapped around a common axis  
@ Center conductor: solid copper or braided copper wire  
@ Outer conductor: braided copper wire or foil->protects the center conductor
from electromagnetic interference and is grounded to dissipate noise.  
@ Between the 2 conductors is a layer of dielectric insulation  
@ The outermost layer is a plastic jacket used to protect the cable

^ TP structure  
@ Two conductors are twisted together into a pair
->to resist external/from adjacent wire interference (crosstalk)  
@ The higher the twist rate (per 1m of wire),
the higher the ability to resist crosstalk interference  
->More exp

^ Fiber optic structure  
Coating/Buffer-Cladding-Core  
^ Fiber optic  
@ Uses light waves for transmission: Refraction; Reflection  
@ Not affected by interference  
@ Attenuation: low  
@ Cost: very expensive  
@ Difficult to install  
@ MT-RJ connect 1st pop

^^ Mode  
The path of light as it enters the core of the optical fiber  
Classification:  
1 Multi-mode  
step-index multimode  
graded-index multimode  
2 Single mode

^^ Components  
@ Tx: converts electrical signals into light pulses  
1 LED: used for multi-mode  
2 LASER: used for single mode  
@ Rx (PIN photodiode): converts light pulses into electrical signals

^ Wireless  
Use air as medium  
Radio, Microwave, Infrared, Laser, Satellite, etc  
^^ Why  
@ Eliminates physical constraints  
1 Cannot run cables through complex terrain  
2 Use of mobile devices  
@ Establish a temporary transmission line  
@ Disadvantage: security

^^ Table 1
1 0.01-0.1Mbps
2 0.1-1
3 1-10
4 10-100
5 100-1000
ZigBee 802.15.4 1 WPAN
Bluetooth 802.15.1 2 WPAN
IEEE 802.22 2 WWAN
WiMax IEEE 802.16 2,3 LAN-MAN
IEEE 802.20 2,3 MAN-WAN
Wifi 802.11 3&4 LAN
802.15.3/a/c 4&5 PAN-LAN

^^ Table 2
Indoor 10-30m
802.15 1Mbps
802.11b 5-11
802.11a,g 54
802.11n 200
cur 802.11a,c
Outdoor50-200m&Midrange200-4km&Long5-20km
2G IS-95, CDMA, GSM 0.056
3G UMTS/WCDMA, CDMA2000 0.384
3G enhanced UMTS/WCDMA-HSPDA,CDMA2000-1xEVDO 4
802.16 (WiMAX) 5-11
802.11a,g point-to-point 54
@ 5-11+ data