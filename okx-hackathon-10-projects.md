# 10 Rekomendasi Projek OKX Build X Hackathon

Berdasarkan research dari rules hackathon, winner sebelumnya (Firma), dan trend AI agent di DeFi 2025-2026.

---

## 🏆 Arena: X Layer Arena (Full-stack agentic apps)

### 1. **AgentYield** — AI Yield Farming Optimizer
**Concept:** AI agent yang otomatis mencari, compare, dan deploy dana ke yield farming pools dengan APY terbaik di X Layer.

**Fitur:**
- Monitor APY real-time dari berbagai DeFi protocols
- Auto-rebalance portfolio berdasarkan risk tolerance
- Gas optimization (wait untuk gas rendah sebelum execute)
- Auto-compound rewards

**Tech Stack:**
- Onchain OS API untuk data
- Uniswap V3 untuk swaps
- Smart contract untuk vault logic

**Inspirasi:** Yearn Finance + AI agent

---

### 2. **ArbiAgent** — Cross-Chain Arbitrage Bot
**Concept:** AI agent yang deteksi dan execute arbitrage opportunities antar DEX di X Layer dan chain lain.

**Fitur:**
- Real-time price monitoring across DEXs
- Flash loan integration untuk capital efisien
- MEV protection
- Auto-withdraw ke wallet setelah profit

**Tech Stack:**
- Uniswap AI skills untuk routing
- X Layer bridge untuk cross-chain
- Onchain OS untuk execution

**Inspirasi:** Firma (winner S2) + CowSwap

---

### 3. **SocialSignalTrader** — Sentiment-Based Trading Agent
**Concept:** AI agent yang baca social sentiment (X, Telegram, Discord) terus execute trade berdasarkan hype/momentum.

**Fitur:**
- NLP analysis dari social media
- Keyword tracking untuk trending tokens
- Auto-buy saat positive sentiment spike
- Auto-sell saat FUD detected
- Risk management (max exposure per trade)

**Tech Stack:**
- X API + Telegram bot API
- Onchain OS untuk trade execution
- Uniswap untuk swaps

**Inspirasi:** LunarCrush + AI trading bot

---

### 4. **AgentLending** — AI-Powered P2P Lending Marketplace
**Concept:** AI agent yang matching lenders dan borrowers dengan rate optimal, plus auto-liquidation protection.

**Fitur:**
- Credit scoring berdasarkan on-chain history
- Dynamic interest rate based on supply/demand
- Auto-liquidation dengan MEV protection
- Insurance pool untuk default protection

**Tech Stack:**
- Smart contracts untuk lending logic
- Onchain OS untuk data
- Uniswap untuk collateral swaps

**Inspirasi:** Aave + Compound + AI

---

### 5. **NFTFlipAgent** — AI NFT Trading Bot
**Concept:** AI agent yang analyze NFT market, deteksi undervalued NFTs, dan auto-flip untuk profit.

**Fitur:**
- Floor price tracking across marketplace
- Rarity analysis + AI valuation
- Auto-buy saat price < predicted value
- Auto-list saat price target tercapai
- Gas optimization untuk batch transactions

**Tech Stack:**
- OpenSea/Blur API untuk data
- Onchain OS untuk execution
- X Layer untuk low gas fees

**Inspirasi:** NFTNerds + AI arbitrage

---

## 🛠️ Arena: Skills Arena (Reusable agent skills)

### 6. **Skill: PriceOracle** — Multi-DEX Price Aggregator
**Concept:** Reusable skill untuk fetch harga token dari multiple DEXs dengan confidence score.

**Fitur:**
- Aggregate price dari Uniswap, SushiSwap, dll
- Detect outliers (possible manipulation)
- TWAP (Time-Weighted Average Price)
- Confidence score berdasarkan liquidity depth

**Use Case:** Bisa dipake oleh berbagai agent untuk accurate pricing

**Tech Stack:**
- Uniswap AI skills
- Onchain OS API
- X Layer RPC

---

### 7. **Skill: GasOptimizer** — Smart Gas Price Predictor
**Concept:** Skill yang predict gas price optimal untuk transaction execution.

**Fitur:**
- Historical gas analysis
- Time-based prediction (gas usually lower di weekend/malam)
- Transaction queueing (wait untuk gas rendah)
- EIP-1559 maxFeePerGas optimizer

**Use Case:** Semua agent bisa hemat gas dengan skill ini

**Tech Stack:**
- X Layer mempool monitoring
- Onchain OS untuk execution timing

---

### 8. **Skill: RiskScorer** — DeFi Protocol Risk Assessment
**Concept:** Skill yang analyze risk dari DeFi protocols (smart contract risk, audit status, TVL, dll).

**Fitur:**
- Smart contract audit checker
- TVL vs Market Cap ratio
- Developer activity tracking
- Exploit history database
- Risk score 1-100

**Use Case:** Agent bisa avoid high-risk protocols

**Tech Stack:**
- DeFiLlama API
- GitHub API
- Onchain OS

---

### 9. **Skill: UniswapAutoRouter** — AI-Powered Swap Routing
**Concept:** Enhanced Uniswap routing dengan AI prediction untuk minimal slippage.

**Fitur:**
- Multi-hop routing optimization
- Slippage prediction based on liquidity
- MEV-resistant routing
- Split order untuk large trades
- Auto-retry dengan adjusted slippage

**Use Case:** Semua trading agent bisa pake untuk better execution

**Tech Stack:**
- Uniswap AI skills (required untuk hackathon)
- Onchain OS
- X Layer

---

### 10. **Skill: AgentComm** — Inter-Agent Communication Protocol
**Concept:** Standardized protocol untuk AI agents berkomunikasi dan collaborate on-chain.

**Fitur:**
- Message passing antar agents
- Task delegation
- Reputation system (rating antar agents)
- Escrow untuk payment antar agents
- On-chain message verification

**Use Case:** Multi-agent ecosystems (kayak Firma)

**Tech Stack:**
- Smart contracts untuk messaging
- Onchain OS
- X Layer

**Inspirasi:** Firma (winner S2) — 4 agents yang hire/fire each other

---

## 🎯 Rekomendasi Track

| Projek | Arena | Win Probability |
|--------|-------|-----------------|
| AgentYield | X Layer Arena | ⭐⭐⭐⭐⭐ (High demand) |
| ArbiAgent | X Layer Arena | ⭐⭐⭐⭐ (Competitive) |
| SocialSignalTrader | X Layer Arena | ⭐⭐⭐⭐⭐ (Unique) |
| AgentLending | X Layer Arena | ⭐⭐⭐⭐ (Complex) |
| NFTFlipAgent | X Layer Arena | ⭐⭐⭐ (Niche) |
| PriceOracle | Skills Arena | ⭐⭐⭐⭐⭐ (Essential) |
| GasOptimizer | Skills Arena | ⭐⭐⭐⭐ (Utility) |
| RiskScorer | Skills Arena | ⭐⭐⭐⭐ (Safety) |
| UniswapAutoRouter | Skills Arena | ⭐⭐⭐⭐⭐ (Required integration) |
| AgentComm | Skills Arena | ⭐⭐⭐⭐⭐ (Innovation) |

---

## 💡 Tips Menang

1. **Deploy on X Layer mainnet** — judges love live products
2. **Use Onchain OS skills** — required untuk X Layer Arena
3. **Integrate Uniswap AI skills** — bonus points untuk Skills Arena
4. **Real transactions > Demo** — Firma menang karena 77+ mainnet txns
5. **Clear documentation** — judges butuh understand cara kerja
6. **Video demo 1-3 menit** — showcase key features

---

## 📚 Resources

- [OKX Onchain OS](https://web3.okx.com/id/onchainos)
- [X Layer Docs](https://web3.okx.com/id/xlayer)
- [Uniswap AI Tools](https://github.com/Uniswap/uniswap-ai)
- [Firma (Winner S2)](https://github.com/NexusAgentX-dot/firma-system)
- [X Layer Builder Hub Telegram](https://t.me/+JInfz0yF9ihjNGE1)

---

Good luck, Satya-sama! 🚀
