#!/usr/bin/env bash
# Tech Daily Brief - Runs at 08:30 Asia/Jakarta
# Searches tech news, summarizes, generates X content angles

set -e

DATE=$(date +"%Y-%m-%d")
BRIEF="🖥 TECH BRIEF — $DATE

"

# Search queries
QUERIES=(
  "tech news today"
  "new laptop smartphone launch 2025"
  "hardware chip RAM GPU update today"
)

ITEM_COUNT=0
MAX_ITEMS=10

for QUERY in "${QUERIES[@]}"; do
  if [ "$ITEM_COUNT" -ge "$MAX_ITEMS" ]; then
    break
  fi
  
  RESULTS=$(openclaw web-search "$QUERY" --limit 3 2>/dev/null || echo "")
  
  if [ -n "$RESULTS" ]; then
    echo "$RESULTS" | while IFS= read -r line; do
      if [ "$ITEM_COUNT" -ge "$MAX_ITEMS" ]; then
        break
      fi
      
      URL=$(echo "$line" | grep -oP 'https?://[^\s]+' | head -1)
      TITLE=$(echo "$line" | cut -d'|' -f1 | tr -d '\n')
      
      if [ -n "$URL" ] && [ -n "$TITLE" ]; then
        CONTENT=$(openclaw web-fetch "$URL" --max-chars 500 2>/dev/null || echo "")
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

echo "$BRIEF" | openclaw message send --channel telegram --target "689404460"
