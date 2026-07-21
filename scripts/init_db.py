#!/usr/bin/env python3
"""Initialize radar database."""
import sqlite3
import os

DB = os.path.join(os.path.dirname(__file__), '..', 'data', 'radar.db')

conn = sqlite3.connect(DB)
c = conn.cursor()

c.executescript('''
CREATE TABLE IF NOT EXISTS signals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category TEXT NOT NULL,
    subcategory TEXT,
    title TEXT NOT NULL,
    description TEXT,
    url TEXT,
    source_name TEXT,
    source_author TEXT,
    priority TEXT DEFAULT 'signal',
    claim_status TEXT,
    deadline TEXT,
    requirements TEXT,
    who_can_join TEXT,
    published_at TEXT,
    slot TEXT,
    run_date TEXT,
    entered_report INTEGER DEFAULT 0,
    collected_at TEXT DEFAULT (datetime('now', 'localtime'))
);

CREATE TABLE IF NOT EXISTS reads (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    author TEXT,
    published_at TEXT,
    category TEXT,
    main_idea TEXT,
    useful_mechanism TEXT,
    evidence TEXT,
    url TEXT UNIQUE,
    slot TEXT,
    run_date TEXT,
    entered_report INTEGER DEFAULT 0,
    collected_at TEXT DEFAULT (datetime('now', 'localtime'))
);

CREATE TABLE IF NOT EXISTS tools (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    status TEXT,
    description TEXT,
    why_discussed TEXT,
    evidence TEXT,
    is_open_source INTEGER DEFAULT 0,
    pricing TEXT,
    url TEXT,
    github_url TEXT,
    discovery_sources TEXT,
    slot TEXT,
    run_date TEXT,
    entered_report INTEGER DEFAULT 0,
    collected_at TEXT DEFAULT (datetime('now', 'localtime'))
);

CREATE INDEX IF NOT EXISTS idx_signals_category ON signals(category);
CREATE INDEX IF NOT EXISTS idx_signals_priority ON signals(priority);
CREATE INDEX IF NOT EXISTS idx_signals_collected ON signals(collected_at);
CREATE INDEX IF NOT EXISTS idx_reads_collected ON reads(collected_at);
CREATE INDEX IF NOT EXISTS idx_tools_collected ON tools(collected_at);
''')

conn.commit()
conn.close()
print(f"Database OK: {DB}")
