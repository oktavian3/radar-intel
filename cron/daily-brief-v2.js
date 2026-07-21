#!/usr/bin/env node
/**
 * Daily Content Briefing v2
 * Spawns agent sub-sessions for web search + content generation
 */

const { execSync } = require('child_process');
const https = require('https');

const CONFIG = {
  telegramTarget: '689404460',
  maxItems: 10
};

const TOPICS = {
  ai: {
    emoji: '🕖',
    name: 'AI BRIEF',
    queries: ['AI news today', 'new AI tools 2025', 'Claude ChatGPT Gemini update today']
  },
  tech: {
    emoji: '🖥',
    name: 'TECH BRIEF',
    queries: ['tech news today', 'new laptop smartphone launch 2025', 'hardware chip RAM GPU update today']
  },
  web3: {
    emoji: '🔗',
    name: 'WEB3 BRIEF',
    queries: ['crypto news today', 'DeFi update today', 'L2 Ethereum Solana news today']
  }
};

// Direct API calls to OpenClaw gateway
function callOpenClaw(method, path, data = null) {
  return new Promise((resolve, reject) => {
    const options = {
      hostname: 'localhost',
      port: 8080,
      path: path,
      method: method,
      headers: {
        'Content-Type': 'application/json'
      }
    };

    const req = https.request(options, (res) => {
      let body = '';
      res.on('data', chunk => body += chunk);
      res.on('end', () => resolve(body));
    });

    req.on('error', reject);
    if (data) req.write(JSON.stringify(data));
    req.end();
  });
}

async function runBriefing(topicKey) {
  const topic = TOPICS[topicKey];
  const date = new Date().toISOString().split('T')[0];
  
  console.log(`Starting ${topic.name} briefing...`);
  
  // Build comprehensive task for agent
  const task = `Generate a daily content briefing.

TOPIC: ${topic.name}
DATE: ${date}
TARGET: Telegram chat ${CONFIG.telegramTarget}

SEARCH QUERIES:
${topic.queries.map(q => `- "${q}"`).join('\n')}

INSTRUCTIONS:
1. Run web_search for each query above (limit 3-5 results each)
2. For the most relevant/unique results (max ${CONFIG.maxItems} total):
   - Use web_fetch to get article content
   - Write a 1-line headline
   - Write 1 sentence on why it matters
   - Suggest a content angle/hook for X post
   - Include the source URL
3. Format as:

${topic.emoji} ${topic.name} — ${date}

1. **Headline**
   Why it matters: ...
   Content angle: "..."
   Source: url

2. **Headline**
   ...

4. Send the complete briefing to Telegram chat ${CONFIG.telegramTarget}

Skip duplicate stories. Focus on genuinely newsworthy updates. Be concise.`;

  try {
    // Use openclaw CLI to spawn agent
    const cmd = `openclaw sessions:spawn --runtime subagent --mode run --timeout 300 --task '${task.replace(/'/g, "'\"'\"'")}'`;
    
    console.log('Spawning agent...');
    const result = execSync(cmd, { 
      encoding: 'utf8', 
      timeout: 310000,
      stdio: ['pipe', 'pipe', 'pipe']
    });
    
    console.log('Agent result:', result);
  } catch (e) {
    console.error('Error:', e.message);
    process.exit(1);
  }
}

// Main
const topic = process.argv[2];
if (!topic || !TOPICS[topic]) {
  console.error('Usage: node daily-brief-v2.js <ai|tech|web3>');
  console.error('Topics:', Object.keys(TOPICS).join(', '));
  process.exit(1);
}

runBriefing(topic);
