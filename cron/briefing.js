#!/usr/bin/env node
/**
 * Daily Content Briefing - Final Version
 * Uses sessions_spawn to create agent tasks
 * 
 * Setup:
 * 0 7 * * * cd /root/.openclaw/workspace && node cron/briefing.js ai
 * 30 8 * * * cd /root/.openclaw/workspace && node cron/briefing.js tech  
 * 30 9 * * * cd /root/.openclaw/workspace && node cron/briefing.js web3
 */

const { spawn } = require('child_process');

const CONFIG = {
  telegramTarget: '689404460',
  maxItems: 10
};

const TOPICS = {
  ai: {
    emoji: '🕖',
    name: 'AI BRIEF',
    queries: ['AI news past 24 hours', 'new AI tools launched past 24 hours', 'Claude ChatGPT Gemini update past 24 hours']
  },
  tech: {
    emoji: '🖥',
    name: 'TECH BRIEF',
    queries: ['tech news past 24 hours', 'new laptop smartphone launch past 24 hours', 'hardware chip RAM GPU update past 24 hours']
  },
  web3: {
    emoji: '🔗',
    name: 'WEB3 BRIEF',
    queries: ['crypto news past 24 hours', 'DeFi update past 24 hours', 'L2 Ethereum Solana news past 24 hours']
  }
};

function spawnBriefingAgent(topicKey) {
  const topic = TOPICS[topicKey];
  const date = new Date().toISOString().split('T')[0];
  
  const task = `Generate a daily content briefing for ${topic.name} (${date}).

SEARCH THESE QUERIES (focus on past 24 hours):
${topic.queries.map(q => `- "${q}"`).join('\n')}

FOR EACH QUERY:
1. Use web_search tool with the query (prioritize recent results from past 24 hours)
2. Pick the 2-3 most relevant results (avoid duplicates across queries)
3. For each result:
   - Use web_fetch to get the article content
   - Extract headline (1 line)
   - Write "Why it matters" (1 sentence)
   - Suggest "Content angle" (a hook for X post, in quotes)
   - Note the source URL

COMPILE INTO:
${topic.emoji} ${topic.name} — ${date}

1. **Headline**
   Why it matters: ...
   Content angle: "..."
   Source: url

2. **Headline**
   ...

(max ${CONFIG.maxItems} items, skip if not newsworthy)

FINALLY:
Send the complete briefing to Telegram chat ${CONFIG.telegramTarget} using the message tool.

Be concise. No fluff. Focus on genuinely newsworthy updates.`;

  console.log(`[${topic.name}] Spawning agent...`);
  
  // Use openclaw CLI to spawn the agent
  const args = [
    'sessions:spawn',
    '--runtime', 'subagent',
    '--mode', 'run',
    '--timeout', '300',
    '--task', task
  ];
  
  const child = spawn('openclaw', args, {
    stdio: 'inherit',
    cwd: '/root/.openclaw/workspace'
  });
  
  child.on('close', (code) => {
    if (code !== 0) {
      console.error(`[${topic.name}] Agent exited with code ${code}`);
      process.exit(code);
    }
    console.log(`[${topic.name}] Complete!`);
  });
}

// Main
const topic = process.argv[2];
if (!topic || !TOPICS[topic]) {
  console.error('Usage: node briefing.js <ai|tech|web3>');
  console.error('Available:', Object.keys(TOPICS).join(', '));
  process.exit(1);
}

spawnBriefingAgent(topic);
