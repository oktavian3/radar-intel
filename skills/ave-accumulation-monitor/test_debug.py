#!/usr/bin/env python3
"""Debug script for Ave Monitor"""
import sys
import os
sys.path.insert(0, 'scripts')
from ave_monitor import AveAccumulationMonitor

m = AveAccumulationMonitor()

print("="*60)
print("TEST 1: JTO (Should work)")
print("="*60)
token_data = m.get_token_data('JTO', 'solana')
if token_data:
    print(f"Symbol: {token_data.symbol}")
    print(f"Price: {token_data.price}")
    print(f"Price Change: {token_data.price_change_24h}")
    print(f"TVL: {token_data.tvl}")
    print(f"Holders: {token_data.holders}")
else:
    print("FAILED: Token data is None")

print("\n" + "="*60)
print("TEST 2: TRUMP (May not exist)")
print("="*60)
token_data = m.get_token_data('TRUMP', 'solana')
if token_data:
    print(f"Symbol: {token_data.symbol}")
    print(f"Price: {token_data.price}")
else:
    print("FAILED: Token not found")

print("\n" + "="*60)
print("TEST 3: PEPE (ETH)")
print("="*60)
token_data = m.get_token_data('PEPE', 'ethereum')
if token_data:
    print(f"Symbol: {token_data.symbol}")
    print(f"Price: {token_data.price}")
else:
    print("FAILED: Token not found")

print("\n" + "="*60)
print("TEST 4: Search 'TRUMP' on solana")
print("="*60)
search = m._search_token('TRUMP', 'solana')
if search:
    print(f"Found: {search.get('symbol')} - {search.get('name')}")
    print(f"Address: {search.get('token', search.get('address'))}")
else:
    print("No results found")
