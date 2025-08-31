Email
^ SMTP RFC
@ TCP port 25
@ transfer email message from c(mail s initiating connection) to s
@@ direct transfer: sending server (acting like client) to receiving server
@ three phases of transfer
1 SMTP handshaking (greeting)
2 SMTP transfer of messages
3 SMTP closure
@ command/response interaction (like HTTP)
commands: ASCII text
response: status code and phrase

^^ mail access protocols
@ SMTP: delivery/storage of e-mail messages to receiver's server
@ mail access protocol: retrieval from server
IMAP: Internet Mail Access Protocol: messages stored on server,
IMAP provides retrieval, deletion, folders of stored messages on server
@ HTTP provides web-based interface on top of STMP (to send)
IMAP (or POP) to retrieve e-mail messages

^^ Ex
1 Alice uses UA to compose e-mail to bob@
2 Alice's UA sends message to her mail server using SMTP
message placed in message queue(for out going)
3 client side of SMTP at mail server opens TCP connection with Bob's mail server
4 SMTP client sends Alice's message over the TCP connection
5 Bob's mail server places the message in Bob's mailbox
6 Bob invokes his user agent to read message

^^ VS HTTP
@ HTTP: client pull
@ SMTP: client push
@ both have ASCII command/response interaction, status codes
@ HTTP: each object encapsulated in its own response message
@ SMTP: multiple objects sent in multipart message
A multipart message is a single message that bundles different types
of content together, like pieces in a package.
@ SMTP uses persistent connections
@ SMTP requires message (header & body) to be in 7-bit ASCII
@ SMTP server uses CRLF.CRLF to determine end of message
..........
^ Three major components:
1 user agents
mail reader composing, editing, reading mail messages
e.g., Outlook, iPhone mail client
outgoing, incoming messages stored on server
2 mail servers
mailbox contains incoming messages for user 
message queue of outgoing (to be sent) mail messages
3 simple mail transfer protocol: SMTP
protocol between *mail servers* to send email messages
client: sending mail server
(X user agent)
"server": receiving mail server

^ IMAP VS POP3
1 IMAP (Internet Message Access Protocol): 
Manage emails directly on the server
Local changes sync on the server
Emails kept on server until actively delete
2 POP3 (Post Office Protocol version 3): 
POP3 downloads all emails from s to local & then deletes them from s
Difficult to access the same mailbox from multiple devices.