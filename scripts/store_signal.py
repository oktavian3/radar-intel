#!/usr/bin/env python3
"""Store a raw signal/read/tool into the radar database.

Usage:
  echo '{"type":"signal","category":"crypto","title":"..."}' | python3 store_signal.py
  python3 store_signal.py --file data.jsonl
"""
import json
import sqlite3
import sys
import os

DB = os.path.join(os.path.dirname(__file__), '..', 'data', 'radar.db')

SCHEMA = {
    'signal': {
        'table': 'signals',
        'fields': ['category','subcategory','title','description','url','source_name',
                   'source_author','priority','claim_status','deadline','requirements',
                   'who_can_join','published_at','slot','run_date','entered_report']
    },
    'read': {
        'table': 'reads',
        'fields': ['title','author','published_at','category','main_idea',
                   'useful_mechanism','evidence','url','slot','run_date','entered_report']
    },
    'tool': {
        'table': 'tools',
        'fields': ['name','status','description','why_discussed','evidence',
                   'is_open_source','pricing','url','github_url',
                   'discovery_sources','slot','run_date','entered_report']
    }
}

def insert_one(record):
    rtype = record.pop('type', 'signal')
    schema = SCHEMA.get(rtype)
    if not schema:
        print(f"Unknown type: {rtype}", file=sys.stderr)
        return False

    fields = schema['fields']
    table = schema['table']
    values = [record.get(f) for f in fields]

    # Convert is_open_source to int
    if 'is_open_source' in fields:
        idx = fields.index('is_open_source')
        if isinstance(values[idx], bool):
            values[idx] = 1 if values[idx] else 0
        elif isinstance(values[idx], str):
            values[idx] = 1 if values[idx].lower() in ('yes','true','1') else 0

    placeholders = ','.join(['?' for _ in fields])
    cols = ','.join(fields)

    conn = sqlite3.connect(DB)
    try:
        conn.execute(f"INSERT OR IGNORE INTO {table} ({cols}) VALUES ({placeholders})", values)
        conn.commit()
        print(f"Stored: {rtype} - {record.get('title','')[:60]}")
        return True
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return False
    finally:
        conn.close()

def main():
    if len(sys.argv) > 2 and sys.argv[1] == '--file':
        with open(sys.argv[2]) as f:
            for line in f:
                line = line.strip()
                if line:
                    insert_one(json.loads(line))
    else:
        for line in sys.stdin:
            line = line.strip()
            if line:
                insert_one(json.loads(line))

if __name__ == '__main__':
    main()
