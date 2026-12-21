# US Daily B2B Buying-Triggers & Turnkey CSV Datasets (`FMCSA Freight Brokers` + `SEC Form D Startups`)

[![Download CSV Packs](https://img.shields.io/badge/Live_Preview_%26_CSV_Packs-api.skdatalabs.com%2Fpacks-0284c7?style=for-the-badge)](https://api.skdatalabs.com/packs)
[![Whop Monthly Vault](https://img.shields.io/badge/Monthly_CSV_Vault-$49%2Fmo-10b981?style=for-the-badge)](https://whop.com/checkout/plan_Ke9MbJdfGpeUo)
[![One-Time CSV Kit](https://img.shields.io/badge/One--Time_CSV_Kit-$79-f59e0b?style=for-the-badge)](https://whop.com/checkout/plan_xnkYt9ZgHUTUA)

Pull verified US high-intent B2B buying triggers directly into **Excel CSV, Clay, n8n, Claude, ChatGPT, or Python** — **zero Apify account or `APIFY_TOKEN` required**:

1. **US FMCSA Licensed Freight Brokers & New Trucking Authorities (`/v1/datasets/fmcsa-brokers`):** Active MC dockets, `$75K` broker bonds, `$750K–$5M` BIPD liability insurance, fleet size, principals & direct MCS-150 emails.
2. **US Newly Funded Startups & Private Funds (`/v1/datasets/sec-form-d`):** Daily official SEC EDGAR Form D capital raises (`$500K–$100M+`) with founder/CEO names, corporate websites & verified emails.
3. **US Federal Prime Contract Winners (`/v1/b2b/federal-award-winners`):** DoD, HHS, DHS, VA & NASA contract awards (`$779B+/yr`) with SAM UEI & NAICS.
4. **46 Official Cloud, Medical & Regulated Directories (`/v1/b2b/leads`):** AWS, Microsoft (`374k+`), SAP, Cisco, FedRAMP, CMS NPI (`7M+`), FDA 510(k) & UK/EU regulated professions.

## Quick Start (Zero-Key Live Preview vs. Full Unmasked CSV Export)

1. Free Live Preview (returns 5 real today/recent companies with masked emails/phones):

```bash
curl -s "https://api.skdatalabs.com/v1/datasets/fmcsa-brokers?state=TX" | jq .
curl -s "https://api.skdatalabs.com/v1/datasets/sec-form-d?minAmountUsd=1000000" | jq .
```

2. Full Unmasked Excel CSV Export (with paid skv_live_... key from https://api.skdatalabs.com/packs):

```bash
curl -sL "https://api.skdatalabs.com/v1/datasets/fmcsa-brokers?format=csv&apiKey=skv_live_YOUR_KEY" -o fmcsa_brokers.csv
curl -sL "https://api.skdatalabs.com/v1/datasets/sec-form-d?format=csv&apiKey=skv_live_YOUR_KEY" -o sec_form_d_startups.csv
```

3. Connect Focused B2B MCP to Claude / ChatGPT / Cursor:

```bash
claude mcp add --transport http skdatalabs-b2b https://api.skdatalabs.com/mcp/b2b
```

## Unified Pricing & Turnkey Dataset Packs (Single Source of Truth)

| Plan / Pack | Price | Included Monthly Quota & Deliverables | Instant Checkout (Card or Web3) |
| :--- | :---: | :--- | :--- |
| **Free Preview** | **$0** | **3 live masked B2B previews/mo** (no key needed) + **25 sandbox calls/mo** (`skv_live_...`) | [Get Free Sandbox Key](https://api.skdatalabs.com/clay) |
| **Starter API** | **$29/mo** | **500 full unmasked calls/mo** across all KYB, IBAN, 9-chain USDT Freeze & B2B endpoints + 25 D1 watched vendors | [Unlock Starter ($29)](https://whop.com/sk-data-labs/supplier-iban-invoice-firewall) |
| **Turnkey B2B CSV Pack** | **$49/mo**<br>*(or $79 1-time)* | **Full Unmasked CSV Exports** (*US FMCSA Freight Brokers* & *SEC Form D Funded Startups*) + **2,500 B2B batches/mo** + Clay Webhook | [Unlock CSV Vault ($49)](https://whop.com/checkout/plan_Ke9MbJdfGpeUo) · [1-Time Kit ($79)](https://whop.com/checkout/plan_xnkYt9ZgHUTUA) |
| **Growth All-in-One** | **$99/mo** | **2,500 full KYB + B2B API calls/mo** + **BOTH Weekly FMCSA & SEC Form D CSV Drops** + 200 D1 watched vendors | [Upgrade Growth ($99)](https://api.skdatalabs.com/packs#checkout) |
| **Scale / x402 Agents** | **$299/mo**<br>*(or $0.01–$0.22)* | **10,000 API calls/mo** + 2,000 D1 monitors, or headless pay-per-call **x402 USDC** on Base & Solana | [Scale & Web3 2-Sec Unlock](https://api.skdatalabs.com/packs#checkout) |

> **2-Second Non-Custodial Web3 Activation (Zero Signup):** Send `$29`, `$49`, `$99`, or `$299` USDC/USDT on **Base / Ethereum / BNB / Arbitrum** (`0xFDdE13D4E1503aB8b559681509F9Ab3Cf5F1cF6A`) or **TRON TRC-20** (`TZ2ueDzhLTuYEBceS9QpSYTXJicFMBWh4P`) and paste your `txHash` at **[api.skdatalabs.com/packs](https://api.skdatalabs.com/packs)** (or `POST /v1/billing/buy-pack-x402`).

