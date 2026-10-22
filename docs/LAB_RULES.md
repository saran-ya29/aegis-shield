# Lab Rules (read before AS-04)
1. Test ONLY targets you own or that are in this lab. Attacking anything else is illegal, even "just to see".
2. The lab runs on your own computer, bound to 127.0.0.1. Never expose it to the internet or a shared network.
3. Never use real personal data. Everything in this programme is fictional.
4. Write down every finding with: what, where, how to reproduce, impact, fix. A finding with no evidence is only a rumour.
5. If a tool asks for permission to scan "the whole network", say no and stop.
Start with: `docker compose -f docker-compose.lab.yml up -d`, then open http://127.0.0.1:3000 (Juice Shop) and http://127.0.0.1:8081 (DVWA, follow its setup page).
Free tooling to install on your own machine: OWASP ZAP, Burp Suite Community, Nmap, Semgrep, Bandit, Gitleaks.
