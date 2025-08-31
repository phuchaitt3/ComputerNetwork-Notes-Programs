^ c-s
@ s: 
always-on host;
permanent IP;
often in data centers for scaling
@ c:
may intermittently connected;
may dynamic IP;
*X direct comm other c's*
@ EX:*HTTP,SMTP&IMAP,FTP*

^ P2P:decentralized
@ X always-on
@ arbitrary end systems directly comm
@ P request/provide service P
(self scale: new P new service capa+demands)
@@ P2P has c & s processes
CP: initiates comm
SP: waits to be contacted
@ intermittently connected & change IP
->complex manage
(EX: on-off resources)
@ EX: P2P file sharing [BitTorrent]