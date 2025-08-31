^ Proxy server
intermediary for requests from clients seeking resources from other servers.
1 Hiding IP Address: The proxy server's IP address is visible to the dst s,
not the client's real IP address, which enhances user anonymity.
2 Filtering: Proxies can block access to certain websites or content based on rules 
(e.g., malicious sites, adult content, or social media in a corporate environment).
3 Firewalling: They can act as a basic firewall, preventing direct connections 
between internal networks and external threats.
4 Caching
5 Organizations can use proxies to control and monitor employee internet usage,
enforcing acceptable use policies and logging web activity.
6 By connecting to a proxy server located in a different country, users can 
access content or services that are geographically restricted in their actual location.
7 Load Balancing:In complex server environments, proxies can distribute 
incoming c req across multiple backend ss to prevent any single s from overloaded.
8 Developers can use proxies to inspect HTTP/HTTPS traffic, modify
requests/responses, and test how websites behave under different conditions.
----------
Web caches(Proxy s's)
@ Goal:satisfy c req w/X involving origin server
@ user configures browser to point to a (local) Web cache
@ browser sends all HTTP requests to cache
1 if object in cache: cache returns object to client
2 else cache requests object from origin server,
caches received object, then returns object to client
(also save cache)
@ cache is faster than query
reduce bandwidth usage&improve loading times for users.

@ Web cache acts as both client and server
1 server for original requesting client
2 client to origin server
@ server tells cache about object's allowable caching in response header:
Cache-Control: max-age=<seconds>
Cache-Control: no-cache
@ pros
1 reduce response time for client request
cache is closer to client
2 reduce traffic on an institution's access link
3 Internet is dense with caches
enables poor content providers to more effectively deliver content

^ Conditional GET
@ Goal: don't send object if browser has up-to-date cached version
no object transmission delay (or use of network resources)
1 client: specify date of browser-cached copy in HTTP request
If-modified-since: <date>
2 server: response contains no object if browser-cached copy is up-to-date:
HTTP/1.0 304 Not Modified
Else: 
HTTP/1.0 200 OK
<data>