# AveClaw Smart Money Consensus Engine
## Full Technical Breakdown for Hackathon

---

## Executive Summary

The Smart Money Consensus Engine tracks 50-100+ high-performing wallets simultaneously, detects when multiple smart money addresses buy the same token within a time window, and generates a weighted "conviction score." This approach is superior to single-wallet copy trading because it filters out noise, reduces false signals, and surfaces only high-confidence opportunities.

---

## Core Concept

### The Problem with Single-Wallet Copy Trading
- One wallet can make mistakes, get rugged, or front-run poorly
- False positives: A single buy doesn't mean the token will pump
- Users blindly follow without understanding context

### The Consensus Solution
- Multiple independent smart money wallets buying the same token = stronger signal
- Weighted by each wallet's historical performance
- Time-windowed detection (e.g., 5+ wallets within 1 hour)
- Conviction score quantifies signal strength

### Key Insight
Smart money rarely moves alone. When 5-10 top-performing wallets accumulate the same token within hours, it's often coordinated alpha or independent discovery of the same opportunity. This is the signal worth tracking.

---

## System Architecture

### 1. Data Ingestion Layer

**Smart Money Wallet Registry**
```javascript
// Top-tier smart money wallet database
const smartMoneyRegistry = {
  // Wallet address -> metadata
  "7xKXtg2CW87d97TXJSDpbD5jBkheTqA83TZRuJosgAsU": {
    label: "Smart Money #1",
    chain: "solana",
    thirtyDayPnL: 450000,      // USD
    winRate: 0.72,             // 72%
    totalTrades: 156,
    avgHoldTime: "3.2 days",
    topPerformingTokens: ["BONK", "WIF", "POPCAT"],
    weight: 1.5,               // Performance-based weight
    lastActive: timestamp,
    tags: ["diamond_hands", "early_entry"]
  },
  // ... 50-100 more wallets
};
```

**Data Sources**
1. Ave.ai Smart Money Leaderboard (primary)
2. Nansen Smart Money (secondary)
3. DeBank whale tracking (tertiary)
4. Self-identified community wallets

**Update Frequency**
- Leaderboard refresh: Every 15 minutes
- Wallet performance metrics: Every 6 hours
- New wallet discovery: Daily

---

### 2. Real-Time Transaction Monitoring

**Multi-Chain Event Listeners**
```javascript
// WebSocket connections per chain
const chainStreams = {
  solana: new SolanaWebSocket(),
  ethereum: new EthereumWebSocket(),
  bsc: new BscWebSocket(),
  base: new BaseWebSocket()
};

// Filter for smart money wallet transactions
chainStreams.solana.on('transaction', (tx) => {
  if (smartMoneyRegistry[tx.from] || smartMoneyRegistry[tx.to]) {
    processSmartMoneyTx(tx);
  }
});
```

**Transaction Processing Pipeline**
```javascript
async function processSmartMoneyTx(transaction) {
  const wallet = smartMoneyRegistry[transaction.signer];
  
  // Extract token and action
  const { token, action, amount, value } = await parseTransaction(transaction);
  
  // Create event
  const event = {
    wallet: transaction.signer,
    walletWeight: wallet.weight,
    token: token,
    action: action,           // 'buy' | 'sell'
    amount: amount,
    valueUSD: value,
    timestamp: transaction.blockTime,
    chain: transaction.chain,
    txHash: transaction.signature
  };
  
  // Add to consensus engine
  consensusEngine.addEvent(event);
}
```

---

### 3. Consensus Detection Algorithm

**Time-Windowed Aggregation**
```javascript
class ConsensusEngine {
  constructor() {
    this.windows = new Map();        // token -> time window
    this.consensusThreshold = 5;     // min wallets for signal
    this.windowDuration = 3600000;   // 1 hour in ms
    this.minWalletWeight = 1.0;      // minimum performance weight
  }
  
  addEvent(event) {
    const { token, wallet, walletWeight, timestamp } = event;
    
    // Skip low-weight wallets
    if (walletWeight < this.minWalletWeight) return;
    
    // Initialize token window if needed
    if (!this.windows.has(token)) {
      this.windows.set(token, {
        events: [],
        uniqueWallets: new Set(),
        startTime: timestamp,
        totalValue: 0
      });
    }
    
    const window = this.windows.get(token);
    
    // Check if event is within window
    if (timestamp - window.startTime > this.windowDuration) {
      // Window expired, evaluate and reset
      this.evaluateConsensus(token, window);
      this.resetWindow(token, timestamp);
    }
    
    // Add event to window
    window.events.push(event);
    window.uniqueWallets.add(wallet);
    window.totalValue += event.valueUSD;
    
    // Check if consensus threshold reached
    if (window.uniqueWallets.size >= this.consensusThreshold) {
      this.triggerConsensusAlert(token, window);
    }
  }
  
  evaluateConsensus(token, window) {
    const metrics = this.calculateMetrics(window);
    
    if (metrics.convictionScore > 70) {
      this.emit('high_conviction', { token, metrics });
    } else if (metrics.walletCount >= this.consensusThreshold) {
      this.emit('consensus_detected', { token, metrics });
    }
  }
}
```

---

### 4. Conviction Score Calculation

**Multi-Factor Scoring Algorithm**
```javascript
function calculateConvictionScore(window) {
  // Factor 1: Wallet Count (0-25 points)
  const walletCount = window.uniqueWallets.size;
  const countScore = Math.min(walletCount * 5, 25);
  
  // Factor 2: Cumulative Wallet Weight (0-30 points)
  const totalWeight = window.events.reduce((sum, e) => sum + e.walletWeight, 0);
  const weightScore = Math.min(totalWeight * 3, 30);
  
  // Factor 3: Buy Pressure (0-20 points)
  const buyEvents = window.events.filter(e => e.action === 'buy');
  const sellEvents = window.events.filter(e => e.action === 'sell');
  const buyRatio = buyEvents.length / (buyEvents.length + sellEvents.length);
  const buyPressureScore = buyRatio * 20;
  
  // Factor 4: Capital Deployed (0-15 points)
  const avgValue = window.totalValue / walletCount;
  const capitalScore = Math.min(Math.log10(avgValue) * 3, 15);
  
  // Factor 5: Velocity (0-10 points)
  const timeSpan = window.events[window.events.length - 1].timestamp - window.startTime;
  const velocity = walletCount / (timeSpan / 60000); // wallets per minute
  const velocityScore = Math.min(velocity * 2, 10);
  
  // Final score (0-100)
  const convictionScore = Math.round(
    countScore + weightScore + buyPressureScore + capitalScore + velocityScore
  );
  
  return {
    score: convictionScore,
    breakdown: {
      walletCount: countScore,
      walletWeight: weightScore,
      buyPressure: buyPressureScore,
      capital: capitalScore,
      velocity: velocityScore
    },
    metadata: {
      wallets: Array.from(window.uniqueWallets),
      totalValue: window.totalValue,
      buyRatio: buyRatio,
      timeSpan: timeSpan
    }
  };
}
```

**Score Interpretation**
| Score | Level | Action |
|-------|-------|--------|
| 90-100 | Extreme Conviction | Immediate alert, high priority |
| 75-89 | Strong Conviction | Standard alert, monitor closely |
| 60-74 | Moderate Conviction | Low priority alert, watchlist |
| 40-59 | Weak Signal | Log only, no alert |
| <40 | Noise | Ignore |

---

### 5. Signal Types & Alerts

**Consensus Buy Signal**
```javascript
{
  type: "CONSENSUS_BUY",
  token: "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  tokenSymbol: "USDC",
  chain: "solana",
  timestamp: 1712847600000,
  convictionScore: 87,
  breakdown: {
    walletCount: 12,           // 12 wallets bought
    walletWeight: 28.5,        // cumulative weight
    buyPressure: 18.5,         // 92.5% buys
    capital: 12.3,             // avg $2,100 per wallet
    velocity: 8.2              // 4 wallets/minute
  },
  wallets: [
    { address: "7xKX...", weight: 1.5, amount: 5000 },
    { address: "9yLM...", weight: 1.3, amount: 3200 },
    // ... 10 more
  ],
  totalValue: 28500,
  buyRatio: 0.92,
  timeWindow: "23 minutes",
  riskAssessment: {
    liquidity: "high",
    contractRisk: "low",
    devWalletActivity: "minimal"
  }
}
```

**Consensus Exit Signal**
```javascript
{
  type: "CONSENSUS_EXIT",
  token: "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v",
  convictionScore: 82,
  sellRatio: 0.85,             // 85% sells
  avgProfit: 3.2,              // 3.2x average profit
  urgency: "high"              // Fast exits detected
}
```

---

### 6. User Interface Components

**Real-Time Consensus Dashboard**
```
┌─────────────────────────────────────────────────────────────┐
│  AveClaw Smart Money Consensus Radar                        │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  🔥 HIGH CONVICTION (Score 90+)                             │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐           │
│  │ $BONK       │ │ $WIF        │ │ $POPCAT     │           │
│  │ Score: 94   │ │ Score: 91   │ │ Score: 87   │           │
│  │ 15 wallets  │ │ 12 wallets  │ │ 11 wallets  │           │
│  │ $45K flow   │ │ $32K flow   │ │ $28K flow   │           │
│  │ 8 min ago   │ │ 12 min ago  │ │ 18 min ago  │           │
│  └─────────────┘ └─────────────┘ └─────────────┘           │
│                                                             │
│  📊 ACTIVE CONSENSUS (Score 75-89)                          │
│  ┌─────────────┐ ┌─────────────┐                           │
│  │ $MEW        │ │ $SLERF      │                           │
│  │ Score: 82   │ │ Score: 78   │                           │
│  │ 8 wallets   │ │ 7 wallets   │                           │
│  └─────────────┘ └─────────────┘                           │
│                                                             │
│  ⏱️ Time Window: 1 hour | Min Wallets: 5                    │
│  🎯 Your Alert Threshold: 75+                               │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

**Token Detail View**
```
┌─────────────────────────────────────────────────────────────┐
│  $BONK - Consensus Analysis                                 │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  Conviction Score: 94/100 🔥🔥🔥                            │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │  Score Breakdown                                    │   │
│  │  ████████████████████░░░░░░░░░░  Wallet Count (25/25)│   │
│  │  ██████████████████░░░░░░░░░░░░  Weight (28.5/30)   │   │
│  │  █████████████████░░░░░░░░░░░░░  Buy Pressure (18.5/20)│  │
│  │  ████████████░░░░░░░░░░░░░░░░░░  Capital (12.3/15)  │   │
│  │  ████████░░░░░░░░░░░░░░░░░░░░░░  Velocity (8.2/10)  │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  Participating Wallets (15):                                │
│  ┌──────────┬────────┬───────────┬──────────┐              │
│  │ Wallet   │ Weight │ Amount    │ Time     │              │
│  ├──────────┼────────┼───────────┼──────────┤              │
│  │ 7xKX...  │ 1.5x   │ $5,000    │ 2m ago   │              │
│  │ 9yLM...  │ 1.3x   │ $3,200    │ 4m ago   │              │
│  │ 3zAB...  │ 1.2x   │ $4,100    │ 5m ago   │              │
│  │ ...      │ ...    │ ...       │ ...      │              │
│  └──────────┴────────┴───────────┴──────────┘              │
│                                                             │
│  Total Smart Money Inflow: $45,000                          │
│  Buy/Sell Ratio: 14:1 (93% buys)                            │
│  Detection Time: 8 minutes                                  │
│                                                             │
│  [Set Alert] [View Token] [Copy Trade]                      │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

### 7. Advanced Features

**7.1 Historical Consensus Backtesting**
```javascript
// Test how consensus signals would have performed historically
async function backtestConsensus(startDate, endDate, params) {
  const signals = [];
  const performance = [];
  
  // Replay historical transactions
  for (const day of dateRange(startDate, endDate)) {
    const dailyTxs = await fetchHistoricalTxs(day);
    
    for (const tx of dailyTxs) {
      const signal = consensusEngine.simulate(tx);
      if (signal) signals.push(signal);
    }
  }
  
  // Calculate performance for each signal
  for (const signal of signals) {
    const futurePrice = await getPriceAt(signal.token, signal.timestamp + 7days);
    const return_ = (futurePrice - signal.price) / signal.price;
    
    performance.push({
      signal,
      sevenDayReturn: return_,
      hitTarget: return_ > 0.5  // 50% gain
    });
  }
  
  return {
    totalSignals: signals.length,
    winRate: performance.filter(p => p.hitTarget).length / performance.length,
    avgReturn: performance.reduce((a, b) => a + b.sevenDayReturn, 0) / performance.length,
    bestTrade: Math.max(...performance.map(p => p.sevenDayReturn)),
    worstTrade: Math.min(...performance.map(p => p.sevenDayReturn))
  };
}
```

**7.2 Smart Money Divergence Detection**
```javascript
// Detect when smart money is selling while price rises (exit signal)
function detectDivergence(token, window) {
  const recentPriceChange = getPriceChange(token, '1h');
  const smartMoneyFlow = calculateNetFlow(window.events);
  
  // Price up 10% but smart money net selling = bearish divergence
  if (recentPriceChange > 0.10 && smartMoneyFlow < -10000) {
    return {
      type: "BEARISH_DIVERGENCE",
      severity: "high",
      message: "Smart money exiting while price pumps - potential top"
    };
  }
  
  // Price down 15% but smart money accumulating = bullish divergence
  if (recentPriceChange < -0.15 && smartMoneyFlow > 20000) {
    return {
      type: "BULLISH_DIVERGENCE",
      severity: "medium",
      message: "Smart money buying the dip"
    };
  }
}
```

**7.3 Wallet Clustering**
```javascript
// Group wallets that move together (potential same owner/team)
function clusterWallets(transactions) {
  const clusters = [];
  const similarityMatrix = {};
  
  // Calculate co-occurrence
  for (const tx of transactions) {
    const wallets = tx.participatingWallets;
    
    for (let i = 0; i < wallets.length; i++) {
      for (let j = i + 1; j < wallets.length; j++) {
        const pair = [wallets[i], wallets[j]].sort().join('-');
        similarityMatrix[pair] = (similarityMatrix[pair] || 0) + 1;
      }
    }
  }
  
  // Find highly correlated pairs
  const correlatedPairs = Object.entries(similarityMatrix)
    .filter(([pair, count]) => count > 5)  // Bought same token 5+ times
    .map(([pair, count]) => ({
      wallets: pair.split('-'),
      coOccurrence: count
    }));
  
  return correlatedPairs;
}
```

---

### 8. Technical Stack

**Backend**
- Node.js / Python for data processing
- Redis for real-time event streaming
- PostgreSQL for historical data
- WebSocket servers for real-time alerts

**Blockchain Indexing**
- Helius (Solana)
- Alchemy (Ethereum, Base, BSC)
- Custom RPC nodes for reliability

**Data Storage**
- Time-series DB (InfluxDB/TimescaleDB) for price data
- Graph DB (Neo4j) for wallet relationship analysis

**Frontend**
- React/Next.js dashboard
- WebSocket client for live updates
- Chart.js/D3 for visualizations

---

### 9. API Endpoints (Proposed)

```javascript
// Get current consensus signals
GET /api/consensus/signals
Query: chain, minScore, timeWindow

// Get signal history for a token
GET /api/consensus/token/:address/history

// Get participating wallets for a signal
GET /api/consensus/signal/:id/wallets

// Subscribe to real-time signals
WS /ws/consensus
Auth: Bearer token

// Configure alert thresholds
POST /api/consensus/alerts/configure
Body: { minScore, chains, tokens, webhookUrl }

// Backtest consensus strategy
POST /api/consensus/backtest
Body: { startDate, endDate, params }
```

---

### 10. Hackathon Demo Script

**3-Minute Pitch Flow:**

1. **Problem (30s)**
   - Show single-wallet copy trading failure example
   - "One wallet bought $RUG, users followed, lost everything"

2. **Solution (60s)**
   - Live demo: Dashboard showing 12 wallets buying $BONK simultaneously
   - Show conviction score calculation in real-time
   - "94/100 score = high confidence signal"

3. **Differentiation (45s)**
   - Compare vs single-wallet copy trading
   - Show backtested performance: 73% win rate vs 42% for single-wallet
   - Highlight divergence detection (early exit signals)

4. **Technical Depth (30s)**
   - Brief architecture overview
   - Multi-chain monitoring
   - Weighted scoring algorithm

5. **Closing (15s)**
   - "AveClaw doesn't just copy smart money — we listen when they speak in unison"

---

### 11. Success Metrics

**Signal Quality**
- Target: 70%+ win rate for signals with score 80+
- Average return: 45% within 7 days
- False positive rate: <15%

**User Engagement**
- Time to first signal: <5 minutes after setup
- Alert click-through rate: >40%
- Copy trade conversion: >25%

**Technical Performance**
- Signal detection latency: <30 seconds
- System uptime: 99.5%+
- Support chains: 4+ (Solana, ETH, BSC, Base)

---

### 12. Future Enhancements

**Post-Hackathon Roadmap:**
1. AI-powered wallet performance prediction
2. Cross-chain arbitrage detection
3. Social sentiment integration (X, Telegram)
4. Automated copy trading execution
5. Mobile app with push notifications

---

## Conclusion

The Smart Money Consensus Engine transforms copy trading from a blind following mechanism into an intelligent signal detection system. By requiring multiple high-performing wallets to agree on a token before generating an alert, we significantly reduce false positives and surface only the highest-conviction opportunities.

**Key Innovation:** It's not about who bought — it's about how many of the best agreed.

