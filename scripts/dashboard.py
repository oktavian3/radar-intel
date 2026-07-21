#!/usr/bin/env python3
"""Radar Dashboard - simple web UI to view raw data."""
import sqlite3
import json
import os
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

DB = os.path.join(os.path.dirname(__file__), '..', 'data', 'radar.db')
HOST = '0.0.0.0'
PORT = 8080

HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Radar Dashboard</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,system-ui,sans-serif;background:#0d1117;color:#c9d1d9;padding:20px}
.header{display:flex;justify-content:space-between;align-items:center;margin-bottom:24px;flex-wrap:wrap;gap:12px}
h1{font-size:24px;color:#58a6ff}
.stats{display:flex;gap:16px;flex-wrap:wrap}
.stat{background:#161b22;padding:12px 20px;border-radius:8px;border:1px solid #30363d;text-align:center}
.stat-num{font-size:28px;font-weight:700;color:#58a6ff}
.stat-label{font-size:12px;color:#8b949e;margin-top:4px}
.filters{display:flex;gap:12px;margin-bottom:20px;flex-wrap:wrap}
.filters select,.filters input{background:#161b22;border:1px solid #30363d;color:#c9d1d9;padding:8px 12px;border-radius:6px;font-size:14px}
.filters button{background:#238636;color:#fff;border:none;padding:8px 16px;border-radius:6px;cursor:pointer;font-size:14px}
table{width:100%;border-collapse:collapse;font-size:13px}
th{background:#161b22;color:#8b949e;text-align:left;padding:8px 12px;border-bottom:2px solid #30363d;position:sticky;top:0}
td{padding:8px 12px;border-bottom:1px solid #21262d;max-width:300px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
tr:hover{background:#161b22}
.badge{display:inline-block;padding:2px 8px;border-radius:10px;font-size:11px;font-weight:600}
.badge-crypto{background:#1a3a2a;color:#3fb950}
.badge-ai{background:#1a2a3a;color:#58a6ff}
.badge-reads{background:#2a1a3a;color:#bc8cff}
.badge-tools{background:#3a2a1a;color:#d29922}
.badge-high{background:#3d1214;color:#f85149}
.badge-medium{background:#3d2a0a;color:#d29922}
.badge-signal{background:#1a2a1a;color:#3fb950}
.pagination{display:flex;justify-content:center;gap:12px;margin-top:20px}
.pagination a{color:#58a6ff;text-decoration:none;padding:8px 16px;border:1px solid #30363d;border-radius:6px}
.pagination span{color:#8b949e;padding:8px}
.refresh{color:#8b949e;font-size:12px;text-align:right;margin-top:8px}
@media(max-width:768px){td{max-width:150px}}
</style>
</head>
<body>
<div class="header">
<h1>📡 Radar Dashboard</h1>
<div class="stats" id="stats"></div>
</div>
<div class="filters">
<select id="catFilter" onchange="loadData(1)">
<option value="">All Categories</option>
<option value="crypto">Crypto & CT</option>
<option value="ai">AI Update</option>
<option value="read">Raw Reads</option>
<option value="tool">Viral Tools</option>
</select>
<select id="priFilter" onchange="loadData(1)">
<option value="">All Priority</option>
<option value="high">High</option>
<option value="medium">Medium</option>
<option value="signal">Signal</option>
</select>
<input type="text" id="searchInput" placeholder="Search..." onkeyup="if(event.key==='Enter')loadData(1)">
<button onclick="loadData(1)">Search</button>
</div>
<div style="overflow-x:auto"><table><thead><tr>
<th>Time</th><th>Category</th><th>Title</th><th>Sub</th><th>Priority</th><th>Source</th>
</tr></thead><tbody id="tableBody"></tbody></table></div>
<div class="pagination" id="pagination"></div>
<div class="refresh"><span id="countInfo"></span></div>

<script>
let currentPage=1, totalPages=1, totalItems=0;
function loadData(page){
  currentPage=page;
  const cat=document.getElementById('catFilter').value;
  const pri=document.getElementById('priFilter').value;
  const q=document.getElementById('searchInput').value;
  fetch('/api/data?page='+page+'&cat='+cat+'&pri='+pri+'&q='+encodeURIComponent(q))
    .then(r=>r.json()).then(d=>{
      const tbody=document.getElementById('tableBody');
      tbody.innerHTML='';
      d.items.forEach(item=>{
        const badgeClass=item.category==='crypto'?'crypto':item.category==='ai'?'ai':item.category==='read'?'reads':item.category==='tool'?'tools':'crypto';
        const priClass=item.priority==='high'?'high':item.priority==='medium'?'medium':'signal';
        const title=item.title||item.name||'-';
        const sub=item.subcategory||item.author||item.status||'-';
        const url=item.url||item.github_url||'';
        const time=item.collected_at||'';
        const source=item.source_name||item.discovery_sources||item.author||'-';
        tbody.innerHTML+='<tr><td>'+time.slice(5,16)+'</td><td><span class="badge badge-'+badgeClass+'">'+item.category+'</span></td><td>'+(url?'<a href="'+url+'" target="_blank" style="color:#58a6ff">'+title+'</a>':title)+'</td><td style="color:#8b949e">'+sub+'</td><td><span class="badge badge-'+priClass+'">'+item.priority+'</span></td><td style="color:#8b949e">'+source+'</td></tr>';
      });
      totalPages=d.total_pages;
      totalItems=d.total;
      const stats=document.getElementById('stats');
      stats.innerHTML='<div class="stat"><div class="stat-num">'+d.stats.total+'</div><div class="stat-label">Total Signals</div></div><div class="stat"><div class="stat-num">'+d.stats.today+'</div><div class="stat-label">Today</div></div><div class="stat"><div class="stat-num">'+d.stats.crypto+'</div><div class="stat-label">Crypto</div></div><div class="stat"><div class="stat-num">'+d.stats.ai+'</div><div class="stat-label">AI</div></div><div class="stat"><div class="stat-num">'+d.stats.reads+'</div><div class="stat-label">Reads</div></div><div class="stat"><div class="stat-num">'+d.stats.tools+'</div><div class="stat-label">Tools</div></div>';
      document.getElementById('countInfo').textContent='Page '+page+' of '+totalPages+' | '+totalItems+' total items';
      renderPagination();
    });
}
function renderPagination(){
  const p=document.getElementById('pagination');
  let h='';
  if(currentPage>1) h+='<a href="#" onclick="loadData('+(currentPage-1)+');return false">← Prev</a>';
  h+='<span>'+currentPage+' / '+totalPages+'</span>';
  if(currentPage<totalPages) h+='<a href="#" onclick="loadData('+(currentPage+1)+');return false">Next →</a>';
  p.innerHTML=h;
}
loadData(1);
</script>
</body>
</html>'''

def get_stats(c):
    today = __import__('datetime').date.today().isoformat()
    total = c.execute("SELECT COUNT(*) FROM signals").fetchone()[0] + \
            c.execute("SELECT COUNT(*) FROM reads").fetchone()[0] + \
            c.execute("SELECT COUNT(*) FROM tools").fetchone()[0]
    today_count = c.execute("SELECT COUNT(*) FROM signals WHERE collected_at >= ?", (today,)).fetchone()[0] + \
                  c.execute("SELECT COUNT(*) FROM reads WHERE collected_at >= ?", (today,)).fetchone()[0] + \
                  c.execute("SELECT COUNT(*) FROM tools WHERE collected_at >= ?", (today,)).fetchone()[0]
    crypto = c.execute("SELECT COUNT(*) FROM signals WHERE category='crypto'").fetchone()[0]
    ai = c.execute("SELECT COUNT(*) FROM signals WHERE category='ai'").fetchone()[0]
    reads = c.execute("SELECT COUNT(*) FROM reads").fetchone()[0]
    tools = c.execute("SELECT COUNT(*) FROM tools").fetchone()[0]
    return {'total': total, 'today': today_count, 'crypto': crypto, 'ai': ai, 'reads': reads, 'tools': tools}

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path == '/':
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(HTML.encode())
            return

        if path == '/api/data':
            params = parse_qs(parsed.query)
            page = int(params.get('page', [1])[0])
            cat = params.get('cat', [''])[0]
            pri = params.get('pri', [''])[0]
            q = params.get('q', [''])[0]
            per_page = 50

            conn = sqlite3.connect(DB)
            conn.row_factory = sqlite3.Row
            c = conn.cursor()

            # Build query
            where = []
            args = []
            if cat:
                if cat == 'read':
                    # reads are from reads table
                    pass
                elif cat == 'tool':
                    pass
                else:
                    where.append("category = ?")
                    args.append(cat)

            if pri:
                where.append("priority = ?")
                args.append(pri)

            if q:
                where.append("(title LIKE ? OR description LIKE ? OR source_name LIKE ?)")
                qs = f"%{q}%"
                args.extend([qs, qs, qs])

            if cat == 'read':
                w = ' AND '.join(where) if where else '1'
                total = c.execute(f"SELECT COUNT(*) FROM reads WHERE {w}", args).fetchone()[0]
                offset = (page - 1) * per_page
                rows = c.execute(f"SELECT 'read' as category, title, author as subcategory, main_idea as description, url, 'read' as priority, '' as source_name, published_at as collected_at, '' as name, '' as status, '' as discovery_sources, '' as github_url, '' as subcategory2 FROM reads WHERE {w} ORDER BY collected_at DESC LIMIT ? OFFSET ?", args + [per_page, offset]).fetchall()
            elif cat == 'tool':
                w = ' AND '.join(where) if where else '1'
                total = c.execute(f"SELECT COUNT(*) FROM tools WHERE {w}", args).fetchone()[0]
                offset = (page - 1) * per_page
                rows = c.execute(f"SELECT 'tool' as category, name as title, status as subcategory, description, url, 'signal' as priority, discovery_sources as source_name, collected_at, name, status, discovery_sources, github_url, '' as subcategory2 FROM tools WHERE {w} ORDER BY collected_at DESC LIMIT ? OFFSET ?", args + [per_page, offset]).fetchall()
            else:
                w = ' AND '.join(where) if where else '1'
                total = c.execute(f"SELECT COUNT(*) FROM signals WHERE {w}", args).fetchone()[0]
                offset = (page - 1) * per_page
                rows = c.execute(f"SELECT category, title, subcategory, description, url, priority, source_name, collected_at, '' as name, '' as status, '' as discovery_sources, '' as github_url, subcategory FROM signals WHERE {w} ORDER BY collected_at DESC LIMIT ? OFFSET ?", args + [per_page, offset]).fetchall()

            stats = get_stats(c)
            conn.close()

            items = [dict(r) for r in rows]

            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps({
                'items': items,
                'page': page,
                'total_pages': max(1, -(-total // per_page)),
                'total': total,
                'stats': stats
            }).encode())
            return

        self.send_response(404)
        self.end_headers()

    def log_message(self, format, *args):
        pass  # quiet

if __name__ == '__main__':
    server = HTTPServer((HOST, PORT), Handler)
    print(f"📡 Radar Dashboard: http://localhost:{PORT}")
    print(f"   Public access: http://<ip>:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down")
        server.server_close()
