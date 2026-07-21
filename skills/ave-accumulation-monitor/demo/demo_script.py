#!/usr/bin/env python3
"""
Ave Accumulation Monitor - Hackathon Demo Script
Run this to demonstrate all features without Telegram.
"""

import os
import sys
import time

# Add scripts to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'scripts'))
from ave_monitor import AveAccumulationMonitor

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60 + "\n")

def print_separator():
    print("\n" + "-"*60 + "\n")

def demo_single_analysis():
    """Demo 1: Single Token Analysis"""
    print_header("DEMO 1: Single Token Analysis")
    
    monitor = AveAccumulationMonitor()
    
    tokens = [
        ("jup", "solana", "Jupiter - DEX Aggregator"),
        ("pepe", "ethereum", "PEPE - Meme Coin"),
        ("trump", "solana", "TRUMP - Political Meme"),
    ]
    
    for token, chain, desc in tokens:
        print(f"🔍 Analyzing: {token.upper()} ({chain})")
        print(f"   Description: {desc}")
        print("   Fetching data...", end=" ")
        
        try:
            result = monitor.analyze_token(token, chain)
            
            if "error" in result:
                print(f"❌ Error: {result['error']}")
                continue
            
            print("✅ Done!")
            print(f"\n   📊 Score: {result['score']['total']}/100")
            print(f"   💰 Price: ${result['price']:.4f}")
            print(f"   📈 24h Change: {result['price_change_24h']:+.1f}%")
            print(f"   🏦 TVL: ${result['tvl']/1e6:.2f}M")
            print(f"   👥 Holders: {result['holders']:,}")
            
            if result.get("whales"):
                print(f"\n   🐋 Top Whales:")
                for w in result["whales"][:3]:
                    addr = f"{w['address'][:6]}...{w['address'][-4:]}"
                    print(f"      {addr}: {w['balance_ratio']:.2f}%")
            
            print_separator()
            time.sleep(1)
            
        except Exception as e:
            print(f"❌ Error: {e}")
            print_separator()

def demo_sweep_scan():
    """Demo 2: Sweep Category Scan"""
    print_header("DEMO 2: Sweep Category Scan")
    
    monitor = AveAccumulationMonitor()
    
    categories = [
        ("meme", "solana", 5),
        ("trending", "solana", 3),
    ]
    
    for category, chain, limit in categories:
        print(f"🔍 Sweeping: {category.upper()} on {chain}")
        print(f"   Top {limit} tokens by accumulation score\n")
        
        try:
            results = monitor.sweep_category(category, chain, limit)
            
            print(f"   Found {len(results)} tokens:\n")
            
            for i, r in enumerate(results[:limit], 1):
                s = r["score"]
                alert_emoji = {"green": "🟢", "yellow": "🟡", "orange": "🟠", "red": "🔴"}.get(s["alert_level"], "⚪️")
                
                print(f"   {i}. {r['token'].upper()}")
                print(f"      Score: {s['total']}/100 {alert_emoji}")
                print(f"      Risk-Adj: {s['risk_adjusted']}/100")
                print(f"      Price: ${r['price']:.4f}")
                print(f"      TVL: ${r['tvl']/1e6:.2f}M")
                
                # Signal indicators
                signals = []
                if s["whale_score"] >= 20:
                    signals.append("🐋 Whale")
                if s["anomaly_score"] >= 8:
                    signals.append("📊 Anomaly")
                if s["pattern_match"] >= 8:
                    signals.append("📚 Pattern")
                
                if signals:
                    print(f"      Signals: {' '.join(signals)}")
                print()
            
            print_separator()
            time.sleep(1)
            
        except Exception as e:
            print(f"❌ Error: {e}")
            print_separator()

def demo_accumulation_signals():
    """Demo 3: Explain Accumulation Signals"""
    print_header("DEMO 3: Accumulation Signals Explained")
    
    signals = [
        ("Volume/Price Divergence", "30 pts", 
         "Volume rising while price flat = quiet accumulation"),
        ("Volume Momentum", "25 pts",
         "Accelerating volume day-over-day"),
        ("TVL Stability", "20 pts",
         "Deep liquidity = smart money confidence"),
        ("Holder Distribution", "15 pts",
         "Growing holders = distribution phase"),
        ("TVL Confidence", "10 pts",
         "Institutional-grade liquidity depth"),
    ]
    
    print("Scoring Breakdown (0-100):\n")
    
    for name, weight, desc in signals:
        print(f"   {name:<30} {weight:>6}")
        print(f"   └─ {desc}\n")
    
    print("   Advanced Signals:")
    print("   ├─ Whale Accumulation Detector  (0-40 pts)")
    print("   ├─ Anomaly Detection (Z-Score)  (0-27 pts)")
    print("   └─ Historical Pattern Match     (0-8 pts)\n")
    
    print("   Score Interpretation:")
    print("   ├─ 75-100: 🔴 Strong Accumulation (High conviction)")
    print("   ├─ 55-74:  🟠 Moderate Signal (Watch closely)")
    print("   ├─ 35-54:  🟡 Weak Signal (Background monitor)")
    print("   └─ 0-34:   🟢 No Signal (Skip)\n")
    
    print_separator()

def demo_watchlist_concept():
    """Demo 4: Watchlist & Auto-Alert Concept"""
    print_header("DEMO 4: Watchlist & Auto-Alert (Concept)")
    
    print("How it works:\n")
    print("   1. Add token to watchlist:")
    print("      /ave watch pepe solana\n")
    print("   2. Bot monitors every 15 minutes\n")
    print("   3. Auto-alert when score crosses thresholds:\n")
    print("      🚨 Score ≥ 75: STRONG SIGNAL!")
    print("      ⚠️  Score ≥ 60: Accumulation Alert\n")
    print("   4. 1-hour cooldown between alerts\n")
    print("   Example alert:")
    print("   ┌─────────────────────────────────────┐")
    print("   │ ⚠️ Alert: PEPE score: 62/100        │")
    print("   │ Run /ave pepe solana for details    │")
    print("   └─────────────────────────────────────┘\n")
    
    print_separator()

def main():
    """Run all demos"""
    print("\n")
    print("╔" + "="*58 + "╗")
    print("║" + " "*15 + "AVE ACCUMULATION MONITOR" + " "*17 + "║")
    print("║" + " "*12 + "Hackathon Demo Script 2026" + " "*14 + "║")
    print("╚" + "="*58 + "╝")
    print("\n")
    
    print("This demo showcases the core features without Telegram.")
    print("Make sure AVE_API_KEY is set in your environment.\n")
    
    if not os.getenv("AVE_API_KEY"):
        print("⚠️  Warning: AVE_API_KEY not set!")
        print("   Export it first: export AVE_API_KEY=your-key\n")
        return
    
    input("Press Enter to start demo...")
    
    try:
        demo_accumulation_signals()
        demo_single_analysis()
        demo_sweep_scan()
        demo_watchlist_concept()
        
        print_header("Demo Complete!")
        print("Try the live bot: @aveclawmonitor_bot")
        print("Or run your own: python3 telegram_bot.py\n")
        
    except KeyboardInterrupt:
        print("\n\nDemo interrupted by user.")
    except Exception as e:
        print(f"\n\nDemo error: {e}")

if __name__ == "__main__":
    main()
