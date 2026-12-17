# US Daily B2B Buying-Triggers Vault CLI (SEC Form D, GovCon, FMCSA & NPI)

[![Try 3 Free Live Scans](https://img.shields.io/badge/Live_Demo-3_Free_Scans_(No_Login)-06b6d4?style=for-the-badge)](https://skdatalabs.com/vault)
[![Whop Monthly](https://img.shields.io/badge/Whop-$49%2Fmo-ff6243?style=for-the-badge)](https://whop.com/checkout/plan_Ke9MbJdfGpeUo)
[![Whop One-Time Kit](https://img.shields.io/badge/One--Time_Kit-$79-14b8a6?style=for-the-badge)](https://whop.com/checkout/plan_xnkYt9ZgHUTUA)

Stop pitching stale, over-scraped lead lists. Pull **fresh US buying-triggers** across all **50 US states + DC** straight from official registries:

> **Zero-login live test (3 free scans, no card):** [skdatalabs.com/vault](https://skdatalabs.com/vault)

## Official Data Feeds

- **SEC Form D Newly Funded Startups:** round size, executives & direct SEC EDGAR filing link.
- **US Federal Contract Winners (USAspending):** $100k-$25M+ awards, SAM UEI & direct contract link.
- **USDOT FMCSA Trucking Fleets (50 States + DC):** active carriers, fleet size, drivers & FMCSA SAFER link.
- **US Healthcare Clinics (CMS NPI, 50 States):** medical/dental practices, phone, taxonomy & CMS NPI link.
- **40+ Enterprise Partner Directories:** SAP, AWS, Microsoft, Red Hat, FedRAMP & more.

## Quick Start (Zero Dependencies — Python 3.9+)

```bash
git clone https://github.com/Stayfinmatch/us-b2b-triggers-vault-cli.git
cd us-b2b-triggers-vault-cli

# Free guest preview (no API key needed)
python3 fetch_triggers.py --feed sec_form_d --query AI

# Paid mode (2,500 batches/mo or 1,500 one-time kit via Whop)
export SKDATALABS_API_KEY="YOUR_WHOP_KEY"
python3 fetch_triggers.py --feed govcon --query cloud --limit 25
```

## Pricing

- **Free Guest Preview:** 3 live scans / hr — [skdatalabs.com/vault](https://skdatalabs.com/vault)
- **Monthly Vault ($49/mo):** 2,500 live batches/mo + 1-click Excel CSV exports + REST/MCP API — [Subscribe](https://whop.com/checkout/plan_Ke9MbJdfGpeUo)
- **One-Time Kit ($79):** 1,500 live batches with zero monthly subscription — [Buy Kit](https://whop.com/checkout/plan_xnkYt9ZgHUTUA)
