DNS:Domain Name System
! port 53 TCP/UDP
UDP more used(?)

^ DNS records RR
@ DNS:distributed DB storing resource records (RR)
@ RR format:(name,value,type,ttl)
1 A:name=hostname,val=IP
2 CNAME:name=alias,val=canonical
3 NS:name=domain(foo.com),val=hostname of authoritative name s for domain
@@ NS + A to get IP of authoritative
@@ Delegation,published by authoritative Ds. Local merely consumes.
4 MX:value is name of SMTP mail server associated with name
@@ MX record points a domain name to the hostname of a mail s;has prio num (low)
@@ user@example.com-MX records of example.com-10 mx1.example.com(mail s)

^ General
@ distributed DB implemented in hierarchy of many name s
@ X centralize:single point fail;traffic volume;distant centralized DB;maintain
@ ~read>write;performance matter
@ DNSSEC-provides security (authentication,message integrity)

^ DNS services:
@ hostname-to-IP-address translation:A Record:Maps a hostname to an IPv4
@ host aliasing:canonical(real),alias names(nickname)
@@ CNAME record maps an alias name to a canonical name
@ mail s aliasing:specify which s(s) accept email for a domain (MX records)
@ load distribution:a single hostname with multiple IP to spread

^ DNS hierarchy
@ Root Ds-TopLevelDomain .com Ds-Authoritative yahoo.com Ds

^^ DNS:root name s
! root Xgo ask, only answer TLD
@ official,contact-of-last-resort by name s that can not resolve name
@ ICANN (Internet Corporation for Assigned Names & Numbers) manage
@ 13 logical root name s worldwide each s replicated many times

^^ Authoritative Ds
@ org's own Ds(s),providing authoritative hostname to IP mappings for org's named hosts
@ maintained by org or service provider

^ Local DNS name s
! local DNS server doesn't strictly belong to hierarchy
! when host makes DNS query, it is first sent to its local DNS s
1 from its local cache, can out of date
2 forwarding request into DNS hierarchy for resolution
@ each ISP has local DNS name server
@ Local query other servers (root, TLD, authoritative) on your behalf. 
@@ X own the definitive records for most domains on the internet->Non-autho
@@ Author-: if it is authoritative s for domain queried.

^ Iterated/Recursive query
^^ Iterated
H->Local Ds
Local<->Root Ds
Local<->TLD Ds
Local<->Autho Ds
Local->H

^^ Recursive
H->Local Ds
Local->Root Ds
Root->TLD Ds
(Root Xsupport recursive)
TLD<->Autho Ds
TLD->Root->Local->H
@ heavy load on upper s's
->Cache

^^ Combined
@ Recursive Query (from client to local resolver):
"You find it for me, I'll wait for the full answer."
@ Iterative Queries (from local resolver to other DNS servers):
"Tell me what you know, or where to go next."
->DNS robust and scalable.

^^ DNS cache
@ once (any) name server learns mapping, it caches mapping,
& immediately returns a cached mapping in response to a query
1 caching improves response time
2 cache entries timeout (disappear) after some time (TTL)
3 TLD servers typically cached in local name servers
@ cached entries may be out-of-date
1 if named host changes IP,Inet- wide until all TTLs expire
2 best-effort name-to-address translation

^ Domain name,Hostname
@ ~Domain name:Second-Level Domain:google;Top-Level Domain:The suffix (.com)
@@ SLD managed by authoritative Ds
@ Hostname is a unique label given to a specific device/service within a domain
@@ Hostname always includes domain name:www. /mail. +google.com
^ Host name,Path name
www.someschool.edu / someDept/pic.gif

^ DNS security
1 DDoS attacks
@ bombard root servers with traffic
not successful to date
traffic filtering
local DNS servers cache IPs of TLD servers, allowing root server bypass
@ bombard TLD servers
potentially more dangerous
2 Spoofing  attacks
@ intercept DNS queries, returning bogus replies
@ DNS cache poisoning
@ DNSSEC authentication services