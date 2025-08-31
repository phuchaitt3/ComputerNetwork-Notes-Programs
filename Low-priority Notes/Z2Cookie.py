^ Cookies
@ HTTP GET/response interaction is stateless
@ no notion of multi-step exchanges of HTTP msg to complete a Web transaction
no need for client/server to track state of multi-step exchange
all HTTP requests are independent of each other
no need for client/server to recover from a partially-completed transaction
@ Ex:a stateful protocol:c makes two changes to X, or none at all

@ Cookies to maintain some state between transactions
1 cookie header line of HTTP response message(msg)
2 cookie header line in next HTTP request message(msg)
3 cookie file kept on user's host, managed by user's browser(protocol endpoints)
4 back-end database at Web site(protocol endpoints)

@ Use:
1 authorization
2 shopping carts
3 recommendations
4 user session state (Web e-mail)
5 track user behavior on a given website (first party cookies)
6 track user behavior across multiple websites (third party cookies) 
without user ever choosing to visit tracker site (!)
@@ tracking may be invisible to user
@@ rather than displayed ad triggering HTTP GET to tracker,
could be an invisible link

@ Cookies and privacy:
@@ cookies permit sites to learn a lot about you on their site.
@@ third party persistent(tracking) cookies allow
common identity (cookie value) tracked across multiple web sites
->targeted ads across websites
@@ 3rd party tracking via cookies
disabled by default in Firefox, Safari browsers
to be disabled in Chrome browser in 2023
@@ subject to GDPR (EU General Data Protection Regulation)
User has explicit control over whether or not cookies are allowed