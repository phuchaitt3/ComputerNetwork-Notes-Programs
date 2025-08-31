^ Sec
^^ Lines of defense:
@ authentication: proving you are who you say you are
cellular networks provides hardware identity via SIM card
no such hardware assist in traditional Internet
@ confidentiality: via encryption
@ integrity checks: digital signatures prevent/detect tampering
@ access restrictions: password-protected VPNs
@ firewalls: specialized "middleboxes" in access and core networks:
off-by-default: filter incoming packets to restrict senders, receivers, applications
detecting/reacting to DOS attacks

^^ malware
@ malware can get in host from:
virus: self-replicating infection by receiving/executing object (e.g., e-mail attachment)
worm: self-replicating infection by passively receiving object that gets itself executed
@ spyware malware record keystrokes, web sites visited, upload info to collection site 
@ infected host can be enrolled in botnet, used for spam or DDoS attacks

^^ Denial of Service (DoS):
attackers make resources (server, bandwidth) unavailable to legitimate traffic 
by overwhelming resource with bogus traffic
1 select target
2 break into hosts around the network (see botnet)
3 send packets to target from compromised hosts

^^ packet interception
packet "sniffing":
@ broadcast media (shared Ethernet, wireless)
@ promiscuous net I reads/records all packets (e.g., including passwords!) passing by
if data not encrypt

^^ fake identity
IP spoofing: send packet with false source address

^^ VPN
A VPN (Virtual Private Network) is a service that creates a secure, encrypted
connection(tunnel) over a public network, such as the internet.
@ Encryption: A VPN encrypts all the data flowing between your device&VPN s.
Third parties cannot read your data traffic.
@ IP Masking: By routing your traffic through a server in a remote location,
VPN hides your actual IP and geo location, replacing it with the s's IP.
@ Enhanced privacy, improved security(esp public Wi-Fi)&access geo restricted.

^^ Firewall
Monitor&control incoming&outgoing net traffic based on predetermined sec rules
At various layers of the OSI model
1 primarily Lay3 for basic packet filtering based on IP addresses
2 Lay4 to filter traffic based on port numbers (e.g., TCP/UDP ports)
3 App-lay firewalls inspect content and protocols like HTTP, FTP, and DNS.