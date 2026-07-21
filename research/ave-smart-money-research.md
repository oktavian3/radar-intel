# Ave.ai Smart Money Deep Research & AveClaw Integration Plan

## Executive Summary

Ave.ai's Smart Money feature is a sophisticated on-chain analytics system that identifies high-performing wallet addresses based on trading frequency, profitability, win rates, and other metrics. This research document outlines how to integrate Smart Money capabilities into AveClaw.

---

## 1. What is Ave.ai Smart Money?

### Core Definition
Smart Money refers to wallet addresses that consistently generate profits on-chain. Ave.ai leverages on-chain big data to analyze:
- Trading frequency
- Profitability (PnL)
- Win rates
- Token distribution performance
- Trading activity patterns

### Supported Chains (as of current docs)
- Solana
- BSC (Binance Smart Chain)
- Base
- Ethereum
- Tron
- Sui

### Key Metrics Tracked

| Metric | Description |
|--------|-------------|
| PnL | Total profit/loss over past 30 days (realized + unrealized) |
| Vol | Total trading volume |
| Txns | Number of trades executed |
| Win Rate | Ratio of profitable trades to total trades |
| 30-Day Token Distribution | Breakdown by profit multiples (10x, 4-10x, 2-4x) |
| Top 3 Profitable Tokens | Highest profit-generating tokens |

---

## 2. Ave.ai API Infrastructure

### API Base URL
```
https://prod.ave-api.com/v2/
```

### Authentication
All API requests require:
```
Header: X-API-KEY: your_api_key
```

### Get API Key
- Register at: https://cloud.ave.ai/register
- Telegram support: https://t.me/ave_ai_cloud

### API Plans
| Plan | Data REST | Data WSS | Trade Chain-Wallet | Trade Proxy-Wallet |
|------|-----------|----------|-------------------|-------------------|
| Free | Yes | No | Yes | No |
| Normal | Yes | No | Yes | Yes |
| Pro | Yes | Yes | Yes | Yes |

---

## 3. Available API Endpoints (from docs)

### Token Search
```
GET https://prod.ave-api.com/v2/tokens?keyword={keyword}
```
Query params: `chain`, `limit` (max 300), `orderby` (tx_volume_u_24h, main_pair_tvl, fdv, market_cap)

### Token Prices
```
POST https://prod.ave-api.com/v2/tokens/price
```
Request body: `token_ids` array (max 200), `tvl_min`, `tx_24h_volume_min`

### Rank Topics
```
GET https://prod.ave-api.com/v2/ranks/topics
```
Returns categories: hot, meme, gainer, solana, new, bsc, loser, eth, base, depin, ai, l2, gamefi, rwa, etc.

### Rank Tokens by Topic
```
GET https://prod.ave-api.com/v2/ranks?topic={topic}
```
Query params: `topic` (required), `limit` (max 300)

---

## 4. Smart Money Features (Web Platform)

### Smart Money Leaderboard
- Default sorted by PnL (30 days)
- Advanced filtering by:
  - Number of tokens in different profit ranges
  - Timestamp of most recent transaction
- Search any wallet address
- View Top 10 popular smart money wallets

### Smart Money Address Detail Page

**Left Panel (Overview):**
- Address name + Twitter profile (if linked)
- Twitter tag (gradient = KOL, gray = regular)
- Wallet native token balance (SOL/BNB/etc)
- Total PnL (selectable period)
- Win rate
- Daily PnL bar chart

**Right Panel (Token Analysis):**
- Top Performing Tokens (ROI, Profit, Distribution)
- Activity Analysis (transaction timeline)
- Interactive bar charts showing trading activity

**Bottom Tables:**
- Activity: Full transaction history
- Holdings: Current token holdings
- Deployed Tokens: Pump tokens deployed by wallet

---

## 5. Copy Trading Features

### Via Telegram Bot (AveSniperBot)
- Access: https://t.me/AveSniperBot
- Commands: `/start`, `/copytrade`, `/trades`

### Copy Trading Modes

**Copy Buy Mode:**
- Fixed Buy: Buy fixed amount as per set value
- Max Copy Buy: Copy purchase amount up to specified maximum
- Proportional Copy Buy: Match smart money's buy ratio

**Copy Sell Mode:**
- Proportional Sell: Sell in same proportion as smart money
- Take Profit/Stop Loss: Auto-sell based on preset thresholds
- Sell Principal at 2X: Auto-sell half when price doubles

### Copy Trading Settings
- Slippage configuration
- Gas fee settings
- Thunder Mode (fast packaging)
- Anti-MEV mode (protection against front-running)
- Minimum liquidity threshold
- Custom buy/sell amounts

---

## 6. Wallet Labels & Classifications

Ave.ai classifies wallets with various labels:

| Label | Meaning |
|-------|---------|
| Smart Money | High profit + win rate, no MEV/insider |
| KOL | Key Opinion Leader (verified) |
| Whale | Balance >= 50 SOL |
| Blue Whale | High balance in blue-chip tokens |
| Sniper | Quick purchase at liquidity addition |
| Diamond Hands | Long holding duration, more buying |
| Paper Hands | Frequent trading, short holds |
| Dev | Token creator wallet |
| Insider | Obtained tokens through improper ways |
| Bundle | Jito Bundle transactions |
| New Token Account | First transaction to acquire token |
| Cabal | Addresses with common creation/funding |

---

## 7. AveClaw Integration Strategy

### Phase 1: Data Layer (Read-Only)

**Smart Money Leaderboard Integration**
```javascript
// Fetch top smart money wallets
GET /v2/smart-money/leaderboard
Params: chain, period, limit, min_pnl, min_win_rate
```

**Wallet Analysis Integration**
```javascript
// Fetch wallet details
GET /v2/wallet/{address}/analysis
Params: chain, period

Response includes:
- PnL summary
- Win rate
- Trading activity
- Holdings
- Token performance
```

**Real-time Alerts (WebSocket - Pro Plan)**
```javascript
// Subscribe to smart money activity
WSS /v2/stream/smart-money
Events: buy, sell, new_position, exit_position
```

### Phase 2: Copy Trading Layer

**Copy Trade Configuration**
```javascript
// Set up copy trading
POST /v2/copy-trade/configure
Body: {
  target_wallet: string,
  chain: string,
  buy_mode: 'fixed' | 'max' | 'proportional',
  buy_amount: number,
  sell_mode: 'proportional' | 'tp_sl' | '2x_principal',
  tp_percentage?: number,
  sl_percentage?: number,
  slippage: number,
  anti_mev: boolean
}
```

**Copy Trade Execution**
```javascript
// Execute copy trade
POST /v2/copy-trade/execute
Body: {
  target_tx: string,
  action: 'buy' | 'sell',
  token: string,
  amount: number
}
```

### Phase 3: Advanced Analytics Layer

**Smart Money Aggregation**
- Track multiple smart money wallets
- Aggregate buy/sell signals
- Detect consensus trades (multiple smart money buying same token)
- Calculate smart money sentiment score

**Performance Tracking**
- Track copied trades performance
- Compare against original smart money PnL
- Calculate copy trading efficiency

---

## 8. Technical Implementation Notes

### Rate Limiting
- Free plan: Limited requests/minute
- Pro plan: Higher limits + WebSocket access

### Data Freshness
- Leaderboard: Updated periodically (likely hourly)
- Wallet data: Near real-time
- Price data: Real-time via WebSocket (Pro)

### Chain Support Priority for AveClaw
1. Solana (highest meme coin activity)
2. BSC (established ecosystem)
3. Base (growing rapidly)
4. Ethereum (blue chips)

### Security Considerations
- API keys should be stored securely
- Copy trading involves real funds - implement safeguards
- Anti-MEV mode recommended for larger trades
- Slippage settings need user education

---

## 9. User Flow for AveClaw

### Discovery Flow
1. User requests smart money leaderboard
2. Display top wallets with key metrics (PnL, Win Rate, Volume)
3. Allow filtering by chain, performance, activity

### Analysis Flow
1. User selects specific wallet
2. Fetch detailed analytics (holdings, history, performance)
3. Display token distribution and activity timeline
4. Show top profitable tokens

### Copy Trading Flow
1. User selects wallet to copy
2. Configure copy parameters (mode, amounts, risk settings)
3. Monitor copy trades in real-time
4. Track performance vs original wallet

### Alert Flow
1. User subscribes to smart money alerts
2. Receive notifications on:
   - New token purchases by tracked wallets
   - Large sells/position exits
   - Consensus signals (multiple wallets)

---

## 10. API Gaps & Questions

Based on research, these endpoints would be needed but aren't explicitly documented:

1. **Smart Money Leaderboard Endpoint**
   - Not clearly documented in API v2 reference
   - May require partnership/enterprise access

2. **Wallet Transaction History**
   - Docs mention activity tables but no clear endpoint
   - May need to use general blockchain explorers

3. **Real-time Smart Money Activity**
   - WebSocket streams mentioned but details unclear
   - Pro plan required

4. **Copy Trading API**
   - Currently only available via Telegram Bot
   - REST API for copy trading may not be public

**Recommendation:** Contact Ave.ai business team (business@ave.ai) for:
- Enterprise API access
- Smart Money specific endpoints
- Copy trading API documentation
- WebSocket stream specifications

---

## 11. Alternative Data Sources

If Ave.ai API has limitations, consider:

1. **Direct Blockchain Indexing**
   - Use The Graph for on-chain data
   - Build custom smart money scoring

2. **Third-party APIs**
   - Nansen (smart money focused)
   - DeBank (wallet tracking)
   - Arkham (on-chain intelligence)

3. **Hybrid Approach**
   - Use Ave.ai for trading/copy functionality
   - Use alternative sources for analytics

---

## 12. Conclusion

Ave.ai provides a robust foundation for Smart Money integration:

**Strengths:**
- Comprehensive smart money leaderboard
- Multi-chain support
- Copy trading via Telegram bot
- Rich wallet analytics
- WebSocket real-time data (Pro)

**Challenges:**
- Some endpoints not publicly documented
- Copy trading currently bot-only (no REST API)
- Pro plan required for advanced features

**Next Steps:**
1. Register for Ave Cloud API key
2. Test available endpoints
3. Contact Ave.ai for enterprise/partnership access
4. Prototype basic smart money tracking
5. Design copy trading integration architecture

---

## Resources

- Ave.ai: https://ave.ai
- Ave Cloud: https://cloud.ave.ai
- API Docs: https://docs.ave.ai
- GitHub: https://github.com/AveCloud/ave-cloud-sill
- Telegram: https://t.me/ave_ai_cloud
- Business: business@ave.ai
