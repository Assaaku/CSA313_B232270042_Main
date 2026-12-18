# Ажил 4 — Synthetic data
AI: ChatGPT (GPT-6.2)
Огноо: 2026-12-18

## Prompt v1
name,email,age,country,role гэсэн баганатай, бодит мэт боловч бүрэн зохиомол 20 хэрэглэгчийн CSV үүсгэ. PII ашиглахгүй.

## AI output
```csv
name,email,age,country,role
Demo Ari,ari.demo@example.com,21,Mongolia,student
Demo Ben,ben.demo@example.com,32,Canada,developer
Demo Cara,cara.demo@example.com,28,Japan,tester
Demo Dani,dani.demo@example.com,35,Germany,manager
Demo Eli,eli.demo@example.com,19,Mongolia,student
Demo Finn,finn.demo@example.com,42,France,engineer
Demo Gia,gia.demo@example.com,26,Korea,tester
Demo Hana,hana.demo@example.com,31,Japan,developer
Demo Ian,ian.demo@example.com,45,Canada,manager
Demo Jia,jia.demo@example.com,23,Mongolia,student
Demo Kai,kai.demo@example.com,29,Germany,engineer
Demo Lina,lina.demo@example.com,34,France,tester
Demo Mina,mina.demo@example.com,20,Korea,student
Demo Noa,noa.demo@example.com,38,Japan,developer
Demo Oren,oren.demo@example.com,27,Mongolia,engineer
Demo Pia,pia.demo@example.com,36,Canada,manager
Demo Quin,quin.demo@example.com,24,France,tester
Demo Rina,rina.demo@example.com,33,Germany,developer
Demo Sora,sora.demo@example.com,22,Korea,student
Demo Theo,theo.demo@example.com,40,Mongolia,engineer
```

## Prompt v2
20 мөрийг дахин үүсгэ. И-мэйл бүр давтагдахгүй, example.com ашигласан, нас нь бүхэл тоо бөгөөд 0-120 хооронд (зааг орохгүй), бүх талбар утгатай байна.

## AI output — тодорхой дүрэмтэй үүсгэгчийн өгөгдөл
```csv
name,email,age,country,role
Demo User 01,demo01@example.com,19,Mongolia,student
Demo User 02,demo02@example.com,20,Japan,tester
Demo User 03,demo03@example.com,21,Canada,developer
Demo User 04,demo04@example.com,22,Germany,engineer
Demo User 05,demo05@example.com,23,France,manager
Demo User 06,demo06@example.com,24,Mongolia,student
Demo User 07,demo07@example.com,25,Japan,tester
Demo User 08,demo08@example.com,26,Canada,developer
Demo User 09,demo09@example.com,27,Germany,engineer
Demo User 10,demo10@example.com,28,France,manager
Demo User 11,demo11@example.com,29,Mongolia,student
Demo User 12,demo12@example.com,30,Japan,tester
Demo User 13,demo13@example.com,31,Canada,developer
Demo User 14,demo14@example.com,32,Germany,engineer
Demo User 15,demo15@example.com,33,France,manager
Demo User 16,demo16@example.com,34,Mongolia,student
Demo User 17,demo17@example.com,35,Japan,tester
Demo User 18,demo18@example.com,36,Canada,developer
Demo User 19,demo19@example.com,37,Germany,engineer
Demo User 20,demo20@example.com,38,France,manager
```
