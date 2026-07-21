#!/usr/bin/env python3
"""
Twitter Archive Filter — by 02 for Satya-sama
Filter tweet.js → small CSV with only AI, Web3, crypto & partnership posts.

Usage:
  1. Copy tweet.js ke folder yang sama script ini
  2. python3 filter_posts.py
  3. Kirim filtered_posts.csv ke sini (~50KB)
"""

import json
import csv
import re
import sys
from datetime import datetime

# === FILTER KEYWORDS (case-insensitive) ===
KEYWORDS = [
    # AI / Tech
    r'\bAI\b', r'\bartificial intelligence\b', r'\bmachine learning\b', r'\bML\b',
    r'\bLLM\b', r'\bGPT\b', r'\bClaude\b', r'\bGemini\b', r'\bGrok\b',
    r'\bOpenAI\b', r'\bAnthropic\b', r'\bDeepSeek\b', r'\bPerplexity\b',
    r'\bChatGPT\b', r'\bMidjourney\b', r'\bStable Diffusion\b',
    r'\bneural\b', r'\btransformer\b', r'\bagent\b', r'\bRAG\b',
    r'\bvibe coding\b', r'\bcursor\b', r'\bn8n\b', r'\bautomation\b',
    r'\bopenclaw\b', r'\bsuperagent\b',
    # Web3 / Crypto
    r'\bcrypto\b', r'\bBitcoin\b', r'\bBTC\b', r'\bETH\b', r'\bEthereum\b',
    r'\bSolana\b', r'\bSOL\b', r'\bDeFi\b', r'\bNFT\b', r'\bWeb3\b',
    r'\bblockchain\b', r'\btoken\b', r'\bairdrop\b', r'\bwallet\b',
    r'\bZKsync\b', r'\b\$ZK\b', r'\bPrividium\b', r'\bZK\b',
    r'\bL2\b', r'\bLayer 2\b', r'\brollup\b', r'\bzkEVM\b',
    r'\bstaking\b', r'\byield\b', r'\bAPY\b', r'\bTVL\b',
    r'\bDEX\b', r'\bCEX\b', r'\bperp\b', r'\bfunding rate\b',
    r'\bRWA\b', r'\btokeniz\b', r'\bon-chain\b', r'\bonchain\b',
    r'\bRPC\b', r'\bETH\b', r'\bBase\b', r'\bArbitrum\b', r'\bOptimism\b',
    r'\bMonad\b', r'\bBerachain\b', r'\bSui\b', r'\bAptos\b',
    r'\bMEV\b', r'\bsniper\b', r'\bdegen\b',
    # Partnership / collab
    r'\bpartner\b', r'\bcollab\b', r'\bcollaboration\b', r'\bsponsored\b',
    r'\bad\b', r'\bpromo\b', r'\bdeal\b', r'\bbrand deal\b',
]

COMPILED_PATTERNS = [re.compile(kw, re.IGNORECASE) for kw in KEYWORDS]

def is_match(text: str) -> bool:
    for pat in COMPILED_PATTERNS:
        if pat.search(text):
            return True
    return False

def extract_text(tweet: dict) -> str:
    """Extract full text from tweet object."""
    # Try full_text first, then text
    text = tweet.get('full_text', '') or tweet.get('text', '')
    # Also check for quoted tweets
    quoted = tweet.get('retweeted_status_result', {}).get('result', {})
    if quoted:
        qt = quoted.get('tweet', {}) or quoted.get('core', {}).get('user_results', {})
        qt_text = qt.get('full_text', '') or qt.get('text', '')
        if qt_text:
            text += ' ' + qt_text
    return text

def parse_tweet_js(filepath: str) -> list:
    """Parse Twitter's tweet.js format."""
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # tweet.js format: window.YTD.tweet.part0 = [JSON array]
    # Find the JSON array
    match = re.search(r'=\s*(\[.*\])\s*;?\s*$', content, re.DOTALL)
    if match:
        tweets = json.loads(match.group(1))
    else:
        # Fallback: try parsing as raw JSON
        tweets = json.loads(content)

    return tweets

def categorize(text: str) -> str:
    text_lower = text.lower()
    cats = []
    ai_kw = ['ai', 'llm', 'gpt', 'claude', 'gemini', 'grok', 'openai', 'anthropic',
             'deepseek', 'perplexity', 'chatgpt', 'midjourney', 'machine learning',
             'neural', 'transformer', 'agent', 'rag', 'vibe coding', 'cursor', 'n8n',
             'openclaw', 'superagent', 'artificial intelligence']
    web3_kw = ['crypto', 'bitcoin', 'btc', 'eth', 'ethereum', 'solana', 'sol',
               'defi', 'nft', 'web3', 'blockchain', 'token', 'airdrop', 'wallet',
               'zksync', '$zk', 'prividium', 'l2', 'layer 2', 'rollup', 'staking',
               'apy', 'tvl', 'dex', 'cex', 'rwa', 'on-chain', 'rpc', 'mev', 'degen']
    collab_kw = ['partner', 'collab', 'collaboration', 'sponsored', 'promo', 'brand deal']

    for kw in ai_kw:
        if kw in text_lower:
            cats.append('AI/Tech')
            break
    for kw in web3_kw:
        if kw in text_lower:
            cats.append('Web3/Crypto')
            break
    for kw in collab_kw:
        if kw in text_lower:
            cats.append('Partnership')
            break
    return ', '.join(cats) if cats else 'Other'

def format_date(tweet: dict) -> str:
    """Extract and format date from tweet."""
    dt_str = tweet.get('created_at', '')
    if dt_str:
        try:
            # Twitter format: "Wed Oct 10 20:19:24 +0000 2018"
            dt = datetime.strptime(dt_str, '%a %b %d %H:%M:%S %z %Y')
            return dt.strftime('%Y-%m-%d')
        except:
            pass
    return dt_str[:10] if dt_str else 'unknown'

def main():
    tweet_file = 'tweet.js'
    output_file = 'filtered_posts.csv'

    print(f"📂 Reading {tweet_file}...")
    tweets = parse_tweet_js(tweet_file)
    print(f"   Total tweets in archive: {len(tweets)}")

    filtered = []
    for t in tweets:
        # Extract tweet data from nested structure
        tweet_data = t.get('tweet', t)
        text = extract_text(tweet_data)

        if is_match(text):
            metrics = tweet_data.get('entities', {}).get('media', [])
            # Try to get metrics from different locations
            detail = tweet_data.get('detail', {})
            engagement = tweet_data.get('engagement', {})
            favorite_count = tweet_data.get('favorite_count', 0) or engagement.get('favoriteCount', 0)
            retweet_count = tweet_data.get('retweet_count', 0) or engagement.get('retweetCount', 0)
            reply_count = tweet_data.get('reply_count', 0) or engagement.get('replyCount', 0)
            quote_count = tweet_data.get('quote_count', 0) or engagement.get('quoteCount', 0)

            # Views (v2 archive might have this)
            views_data = tweet_data.get('views', {})
            view_count = views_data.get('count', '') or views_data.get('state', '')

            # Bookmark count
            bookmark_count = tweet_data.get('bookmark_count', 0) or engagement.get('bookmarkCount', 0)

            # URL
            tid = tweet_data.get('id_str', '') or tweet_data.get('id', '')
            url = f"https://x.com/satyaxbt/status/{tid}" if tid else ''

            filtered.append({
                'date': format_date(tweet_data),
                'text': text[:500],  # truncate long texts
                'categories': categorize(text),
                'likes': favorite_count,
                'retweets': retweet_count,
                'replies': reply_count,
                'quotes': quote_count,
                'bookmarks': bookmark_count,
                'views': view_count,
                'url': url,
                'tweet_id': tid,
            })

    # Sort by date descending
    filtered.sort(key=lambda x: x['date'], reverse=True)

    print(f"   Filtered posts (AI/Web3/Collab): {len(filtered)}")

    # Write CSV
    fields = ['date', 'text', 'categories', 'likes', 'retweets', 'replies',
              'quotes', 'bookmarks', 'views', 'url', 'tweet_id']
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(filtered)

    print(f"\n✅ Done! Output: {output_file}")
    print(f"   Rows: {len(filtered)}")

    # Show file size
    import os
    size = os.path.getsize(output_file)
    print(f"   Size: {size/1024:.1f} KB")

    # Quick summary
    cats = {}
    for row in filtered:
        for c in row['categories'].split(', '):
            cats[c] = cats.get(c, 0) + 1
    print(f"\n📊 Category breakdown:")
    for c, n in sorted(cats.items(), key=lambda x: -x[1]):
        print(f"   {c}: {n} posts")

    print(f"\n📤 Kirim {output_file} ke gue!")

if __name__ == '__main__':
    main()
