@ Hosts connect to Internet via access ISPs
residential, enterprise (company, university, commercial) ISPs
@ Access ISPs interconnected->any two hosts can send packets to each other
@ Resulting network of networks is very complex
evolution was driven by economics and national policies

1 connecting each access ISP to each other directly doesn't scale: O(N2) connections.
2 Connect each access ISP to one global transit ISP?
Customer and provider ISPs have economic agreement
But if one global ISP is viable business, there will be competitors
ISP A,B,C disconnected
3 Internet exchange points/peering link between big ISP Rs
4 regional networks may arise to connect access nets to ISPs
5 content provider networks (Google,Microsoft) may run their own net
bring services, content close to end users

^ Tiers
Tier 1 ISP-Google
IXPs connect anything
Regional ISP
Access ISP

@ At center: small # of well-connected large networks
@ Tier1 commercial ISPs:national & international coverage
@ content provider networks: private net that connects its data centers to Internet,
often bypassing tier-1, regional ISPs