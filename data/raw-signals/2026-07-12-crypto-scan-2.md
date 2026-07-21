# Crypto & Web3 Scan 2 — 2026-07-12 20:20 CEST (01:20 WIB Jul 13)

## Scan scope
- TGE, airdrops, campaigns, testnets, protocol launches
- Funding, acquisitions, stablecoins, prediction markets
- Creator monetization, crypto payments, wallet changes
- Regulation, exchange events, security incidents
- Web3 jobs and community opportunities

---

## SIGNAL 1: Injective SDK npm Supply Chain Attack — Wallet Keys Stolen

**What happened:** On July 8, 2026, attackers compromised a trusted maintainer's GitHub account to inject a backdoor into @injectivelabs/sdk-ts (official TypeScript SDK for Injective blockchain). The malicious code was disguised as a "key-derivation telemetry helper" and silently exfiltrated BIP-39 seed phrases and private keys to an attacker-controlled server whenever a wallet was created or loaded. The payload propagated to 18 npm packages via automatic monorepo publishing within minutes and remained live for ~49 minutes before being reverted. The package has 50,000+ weekly downloads. 87 direct dependencies with cumulative 112,000+ downloads were affected. Security firms Socket, Ox Security, and StepSecurity detected the breach. Clean version 1.20.23 published.

**Deadline:** Active — users who installed v1.20.21 must update and rotate keys immediately.

**Required action:** Check if you or any project uses @injectivelabs/sdk-ts. If version 1.20.21 was installed, treat all private keys/mnemonics as compromised and rotate them. Update to v1.20.23. Check transitive dependencies.

**Risks:** Any wallet created or loaded through the Injective SDK during the 49-minute window may have been compromised. Seed phrases were exfiltrated. The attack targeted developer tooling, not end-user wallets directly — but downstream apps using the SDK were exposed.

**Audience relevance:** HIGH — Supply chain attacks on crypto developer tools are increasingly common. Indonesian crypto developers and DeFi builders using Injective are directly affected. Practical angle: how to detect and respond to npm supply chain attacks.

**Official sources:** Socket security report (July 10); The Hacker News (July 10); BleepingComputer; Injective Labs official post; Cointelegraph

**Shelf life:** SHORT — immediate action required for affected users. Story has ongoing relevance for security awareness.

**Content opportunity:** "Your crypto wallet keys might be stolen through your code editor" — the Injective npm attack as a hook. Explain supply chain attacks in crypto context. Practical checklist: how to audit npm dependencies, check lock files, rotate keys. Strong security content angle.

---

## SIGNAL 2: MetaMask & Phantom "Demonic" Browser Extension Vulnerability — Fixed

**What happened:** Halborn cybersecurity disclosed that MetaMask, Phantom, Brave, and other browser-based crypto wallet extensions suffered from a critical vulnerability codenamed "Demonic" dating back to September 2021. The flaw stored recovery phrases in plaintext on disk when users entered them through non-password input fields. Any attacker or malware with computer access could extract the seed and import the wallet on their own devices. The recovery phrase remained accessible even after system restart or wallet uninstall. MetaMask clarified it affected only a "small segment of users" and already issued mitigations in its latest browser extension update. Phantom also patched. No known user funds reported affected.

**Deadline:** Patched — users should update browser extensions immediately.

**Required action:** Update MetaMask and Phantom browser extensions to latest versions. Consider using hardware wallets for large holdings. Avoid entering seed phrases on shared or compromised computers.

**Risks:** Vulnerability existed for ~5 years. Long tail of users who haven't updated may still be exposed. Malware with disk access can steal seeds.

**Audience relevance:** HIGH — MetaMask and Phantom are the two most popular Web3 wallets among Indonesian users. Practical security content.

**Official sources:** The Block (July 11); BleepingComputer; Halborn security report; CryptoBriefing; Blockworks

**Shelf life:** SHORT for action items. MEDIUM for security awareness narrative.

**Content opportunity:** "MetaMask dan Phantom punya bug 5 tahun — apakah wallet kamu aman?" — practical security check for Indonesian audience. How to verify you're on the patched version. Hardware wallet recommendation.

---

## SIGNAL 3: Q2 2026 — Record 83 Crypto Hacks, Most-Exploited Quarter Ever

**What happened:** DefiLlama data shows Q2 2026 had 83 separate crypto protocol hacks — roughly double the previous record for incident count. Total losses: ~$755M. Despite record attack count, losses were well below Q4 2020's $3.56B (the costliest quarter). April 2026 was confirmed as crypto's most-hacked month ever with ~30 incidents and $625M+ stolen. The two largest incidents: KelpDAO $293M (LayerZero OFT Bridge exploit) and Drift Protocol $280M. Together these accounted for >75% of Q2 losses. Cross-chain bridge vulnerabilities were the biggest source: ~$351M. THORChain also hit for $10.7M.

**Deadline:** No deadline — ongoing security landscape.

**Required action:** General awareness. Users should audit smart contract interactions, use hardware wallets, monitor bridge risks.

**Risks:** Bridge infrastructure remains the most vulnerable attack vector. Attack frequency is increasing even as per-incident losses moderate.

**Audience relevance:** HIGH — Indonesian crypto users heavily exposed to DeFi and cross-chain bridges. Security awareness saves money.

**Official sources:** DefiLlama data; Gadgets360 (July 11); Bitcoin.com News; CryptoBriefing; BitKE

**Shelf life:** Evergreen security angle + Q2 data is fresh.

**Content opportunity:** "Q2 2026: rekor hack crypto paling banyak, tapi kerugiannya turun — kenapa?" — the paradox of more attacks but less damage. What improved (audits, insurance, faster response) and what's still broken (bridges, smart contracts). Practical checklist for Indonesian users.

---

## SIGNAL 4: Gauntlet $125M Series C — SBI Holdings Backs DeFi Risk Infrastructure

**What happened:** Gauntlet, a DeFi risk management and optimization platform, raised $125M in Series C led by Japan's SBI Holdings (TOKYO: 8473, worth >$10B on TSE). This is Gauntlet's largest financing since founding in 2018 (previous: ~$24M Series B in 2022 at ~$1B valuation led by Ribbit Capital). Capital will support: expansion into traditional capital markets, stablecoin coverage expansion (including JPY and MXN stablecoins), new on-chain institutional products, and AI-powered operations. Gauntlet manages >$1.5B in assets across vaults and serves 150+ fintech/institutional clients. SBI Holdings has existing crypto stakes in Morpho, Ripple, and Circle. SBI CEO Yoshitaka Kitao referenced GENIUS Act and CLARITY Act regulatory clarity.

**Deadline:** No immediate deadline. Structural signal.

**Required action:** None for users.

**Risks:** None direct. Signals institutional DeFi infrastructure maturation.

**Audience relevance:** MEDIUM-HIGH — Shows where institutional money is flowing in crypto infrastructure. Japanese financial giant entering DeFi risk management is significant. Indonesian audience interested in crypto career/builder opportunities should understand this space.

**Official sources:** Gauntlet official blog (July 9); Fortune (July 9); CryptoNews; TheSaaSNews

**Shelf life:** Medium — structural trend.

**Content opportunity:** "Bank Jepang masuk DeFi — SBI Holdings invest $125M di Gauntlet" — the TradFi-DeFi convergence narrative. What DeFi risk management means. Why Japanese financial institutions are bullish on on-chain infrastructure.

---

## SIGNAL 5: Sui Hashi — Bitcoin DeFi Testnet Launching July 2026

**What happened:** Mysten Labs' Hashi framework will launch its global testnet in July 2026. Hashi enables native Bitcoin collateral in Sui-based DeFi protocols without synthetic wrappers — users can use real BTC for lending, borrowing, and credit origination on Sui. 20+ institutional partners joined including SwissBorg, Cumberland, Fluid, BitGo, Blockdaemon, Bullish, Erebor Bank, FalconX, and Ledger. Three new partners (Cumberland, Fluid, SwissBorg) announced July 10. This is one of the strongest weekend crypto stories per multiple outlets.

**Deadline:** Testnet launching this month (July 2026). Exact date TBD.

**Required action:** Monitor for testnet launch announcement. Developers can begin testing infrastructure.

**Risks:** Testnet-to-mainnet path uncertain. Market impact depends on on-chain confirmations and exchange liquidity.

**Audience relevance:** MEDIUM-HIGH — Bitcoin DeFi is a major narrative. Sui ecosystem growing in Southeast Asia. Indonesian Sui users should understand Hashi implications.

**Official sources:** CryptoBriefing (July 10); CryptoRank; KuCoin flash news; TradingView; CoinFomania

**Shelf life:** SHORT-MEDIUM — testnet launch imminent.

**Content opportunity:** "Bitcoin bisa dipake di DeFi Sui tanpa wrapper — Hashi testnet launching bulan ini" — explain what native BTC DeFi means vs wrapped BTC. Why this matters for Bitcoin holders who want yield. Sui ecosystem growth angle.

---

## SIGNAL 6: RealFi USDr — Yield-Bearing Stablecoin Testnet on Cardano

**What happened:** RealFi launched its public testnet on July 6, 2026 for USDr (dollar-pegged stablecoin) and sUSDr (yield-bearing token). USDr targets up to 9% APY from real-world assets: money market funds, corporate floating rate bonds, direct lending to fintech, and US T-bills — not crypto-native token incentives. This is an IOG/Charles Hoskinson Cardano project. Testnet Phase 1 tests wallet integrations, staking flows, yield distribution. Mainnet planned later in 2026. Context: GENIUS Act creates new regulatory landscape for yield-bearing stablecoins.

**Deadline:** Testnet live now. Mainnet planned later 2026.

**Required action:** Developers and users can participate in testnet. Watch for mainnet timeline.

**Risks:** Yield is "indicative and variable, not guaranteed." Regulatory uncertainty around yield-bearing stablecoins under GENIUS Act. Cardano ecosystem adoption uncertain.

**Audience relevance:** MEDIUM — Cardano has significant Indonesian community. Yield-bearing stablecoins are a hot topic. 9% APY claim needs scrutiny.

**Official sources:** CoinDesk press release (July 6); NorriWire (July 6); CryptoNews; FFNews; Intellectia.AI

**Shelf life:** MEDIUM — testnet phase, ongoing development.

**Content opportunity:** "Stablecoin yang kasih 9% APY — RealFi USDr di Cardano" — explain yield-bearing stablecoins, how they work, risks. Compare with existing stablecoin yield options. ADA community angle for Indonesian holders.

---

## SIGNAL 7: ESMA Launches EU-Wide Crypto Custody Resilience Sweep

**What happened:** ESMA launched a Common Supervisory Action (CSA) on July 8, 2026 targeting digital operational resilience of authorized Crypto-Asset Service Providers (CASPs), focusing on custody services. National regulators across EU will assess: governance arrangements, key and storage management, transaction controls, incident detection/response, smart contract risks, and third-party provider reliance. Exercise runs H2 2026 to H1 2027. This is part of DORA (Digital Operational Resilience Act) oversight — first full year of application.

**Deadline:** Review runs H2 2026 — H1 2027.

**Required action:** EU-based crypto custody providers must prepare for scrutiny. Users should understand what "regulated custody" means.

**Risks:** Exchanges/CASPs that fail resilience checks may face enforcement. Could affect service availability in EU.

**Audience relevance:** MEDIUM — Indonesian users not directly affected, but signals global trend toward stricter custody regulation. Important context for understanding where crypto infrastructure is heading.

**Official sources:** ESMA official announcement (July 8); TradeInformer; Binance Square; Newscord; Westlaw

**Shelf life:** MEDIUM — regulatory process ongoing.

**Content opportunity:** "EU mulai audit semua crypto custody — apa artinya untuk kita?" — explain what custody resilience means, why it matters, how it affects user funds. Global regulation trend angle.

---

## SIGNAL 8: Mastercard Stablecoin Settlement — Intraday and Weekend Cycles

**What happened:** Mastercard announced on June 3, 2026 it now supports intraday and weekend settlement in regulated stablecoins (USDC, PYUSD, RLUSD). This builds on June 2025 merchant opt-in for USDC settlement and 2023 EEMEA EURC settlement. Visa previously reached $7B annualized stablecoin settlement run rate by April 2026 across 9 blockchains. Mastercard's move is about issuer/acquirer bank settlement plumbing — not consumer checkout — but signals deepening institutional stablecoin integration. A 140-company coalition is also rolling out a new dollar stablecoin.

**Deadline:** Already live (June 2026).

**Required action:** None for retail users. Payment industry participants should monitor.

**Risks:** None direct for users. Signals stablecoins becoming infrastructure layer.

**Audience relevance:** MEDIUM — "Stablecoins are becoming real payment rails" narrative. Important context for understanding where crypto utility is growing. Indonesian fintech/payments angle.

**Official sources:** Mastercard official press release (June 2026); FinanceX Magazine; Transak; Altrady

**Shelf life:** MEDIUM — structural trend, not breaking.

**Content opportunity:** "Mastercard sekarang bisa settle pakai stablecoin 24/7" — what this means for the payments industry. Visa vs Mastercard stablecoin race. Why this matters for crypto utility beyond trading.

---

## SIGNAL 9: India RBI Pushes for Crypto Prohibition

**What happened:** Reuters reported (July 8) that India's Reserve Bank reasserted a call for crypto policy "leaning towards prohibition" to keep cryptocurrencies outside the regulated financial system. Government documents from May-June 2026 show RBI citing tax evasion risks. Tax department estimates: 39 million crypto traders in India holding ~$2.1 billion in digital assets as of May 2026. RBI argues banks should be barred from holding, trading, or offering exposure to crypto and private stablecoins. Parliament's Standing Committee on Finance set to meet RBI in July.

**Deadline:** Parliament meeting in July 2026.

**Required action:** None for Indonesian users, but signals global regulatory divergence.

**Risks:** India ban could affect global crypto market sentiment. Indian exchange users at risk.

**Audience relevance:** MEDIUM — Indonesia's crypto regulatory approach differs from India's. Comparative angle useful. Indonesian audience interested in how other Asian countries handle crypto.

**Official sources:** Reuters (July 8); CoinDesk (July 8); PaymentExpert

**Shelf life:** MEDIUM — regulatory process ongoing.

**Content opportunity:** "India mau ban crypto, Indonesia malah terbuka — kenapa beda?" — comparative regulation angle. Why India's approach is different. What Indonesia can learn. Strong for audience interested in crypto regulation landscape.

---

## SIGNAL 10: Prime Intellect $130M Series A — Decentralized AI Infrastructure

**What happened:** Prime Intellect raised $130M Series A at $1B valuation led by Radical Ventures, with participation from NVIDIA Ventures, Intel Capital, Dell Technologies Capital. Founded 2024, the company provides computing power and tools for enterprises to build AI agents using reinforcement learning. Total funding >$150M. This is part of the broader crypto-AI convergence trend (Paradigm $1.2B AI fund also this week). Global VC hit $510B in H1 2026 — record half-year.

**Deadline:** No immediate deadline.

**Required action:** None for users.

**Risks:** None direct.

**Audience relevance:** MEDIUM — Shows AI+crypto convergence trend. Relevant for Indonesian audience interested in where tech money is flowing. Not directly crypto-native but contextually important.

**Official sources:** TechCrunch (July 8); Axios (July 8); CryptoRank; KuCoin flash news

**Shelf life:** MEDIUM — structural signal.

**Content opportunity:** "AI + crypto makin deket — $130M masuk ke Prime Intellect" — where the money is going. The paradigm shift from crypto-only to AI+crypto crossover.

---

## Summary

| # | Signal | Score | Shelf Life | New vs Previous Scan |
|---|--------|-------|------------|---------------------|
| 1 | Injective SDK npm supply chain attack | 78 | Short | ✅ NEW |
| 2 | MetaMask/Phantom Demonic vulnerability | 72 | Short | ✅ NEW |
| 3 | Q2 2026 record 83 hacks, $755M | 75 | Evergreen | ✅ NEW |
| 4 | Gauntlet $125M Series C (SBI) | 68 | Medium | ✅ NEW |
| 5 | Sui Hashi Bitcoin DeFi testnet | 72 | Short-Medium | ✅ NEW |
| 6 | RealFi USDr testnet on Cardano | 65 | Medium | ✅ NEW |
| 7 | ESMA crypto custody sweep | 62 | Medium | ✅ NEW |
| 8 | Mastercard stablecoin settlement | 65 | Medium | ✅ NEW |
| 9 | India RBI crypto prohibition push | 60 | Medium | ✅ NEW |
| 10 | Prime Intellect $130M | 58 | Medium | ✅ NEW |

**Urgent alert:** None sent. No signal reached ≥85 score with <6h shelf life. Injective SDK attack (score ~78) is important but the 49-minute window has passed — immediate action needed only for affected users, not a breaking event.

**New raw signals stored:** 10
**Deduplication:** All signals are new and not present in the previous crypto scan (2026-07-12-crypto.md).
**Date:** 2026-07-12
**Scan type:** Crypto & Web3 (2nd pass)
