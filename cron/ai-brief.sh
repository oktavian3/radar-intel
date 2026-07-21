#!/usr/bin/env bash
# AI Daily Brief - Runs at 07:00 Asia/Jakarta
# Searches AI news, summarizes, generates X content angles

set -e

DATE=$(date +"%Y-%m-%d")
BRIEF="🕖 AI BRIEF — $DATE

"

# Search queries
QUERIES=(
  "AI news today"
  "new AI tools 2025"
  "Claude ChatGPT Gemini update today"
)

ITEM_COUNT=0
MAX_ITEMS=10

for QUERY in "${QUERIES[@]}"; do
  if [ "$ITEM_COUNT" -ge "$MAX_ITEMS" ]; then
    break
  fi
  
  # Use openclaw web_search (via sessions_spawn or direct tool call)
  # This script runs via cron, so we'll use the openclaw CLI if available
  # or write results to be processed by the agent
  
  RESULTS=$(openclaw web-search "$QUERY" --limit 3 2>/dev/null || echo "")
  
  if [ -n "$RESULTS" ]; then
    # Parse and format results
    # Each result should have: title, snippet, url
    echo "$RESULTS" | while IFS= read -r line; do
      if [ "$ITEM_COUNT" -ge "$MAX_ITEMS" ]; then
        break
      fi
      
      # Extract URL and title from search results
      URL=$(echo "$line" | grep -oP 'https?://[^\s]+' | head -1)
      TITLE=$(echo "$line" | cut -d'|' -f1 | tr -d '\n')
      
      if [ -n "$URL" ] && [ -n "$TITLE" ]; then
        # Fetch content for better summary
        CONTENT=$(openclaw web-fetch "$URL" --max-chars 500 2>/dev/null || echo "")
        
        # Generate summary and content angle
        SUMMARY=$(echo "$CONTENT" | head -c 200)
        ANGLE="X post angle placeholder"
        
        BRIEF+="• **$TITLE**
  Why it matters: $SUMMARY
  Content angle: $ANGLE
  Source: $URL

"
        
        ((ITEM_COUNT++))
      fi
    done
  fi
done

# Send to Telegram
echo "$BRIEF" | openclaw message send --channel telegram --target "689404460"
