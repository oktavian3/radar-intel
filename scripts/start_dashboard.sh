#!/bin/bash
# Start dashboard as a background service
cd "$(dirname "$0")/.."
PIDFILE="data/dashboard.pid"

if [ -f "$PIDFILE" ]; then
    OLD_PID=$(cat "$PIDFILE")
    if kill -0 "$OLD_PID" 2>/dev/null; then
        echo "Dashboard already running (PID $OLD_PID)"
        exit 0
    fi
    rm "$PIDFILE"
fi

nohup python3 scripts/dashboard.py > data/dashboard.log 2>&1 &
echo $! > "$PIDFILE"
echo "Dashboard started (PID $!)"
echo "http://localhost:8080"
