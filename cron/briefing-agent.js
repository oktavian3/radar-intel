#!/usr/bin/env node
/**
 * Daily Content Briefing - Agent-based Implementation
 * Uses OpenClaw sessions_spawn to run web search + summarization
 * 
 * Usage: node briefing-agent.js <ai|tech|web3>
 */

const { execSync } = require('child_process');
const fs = require('fs');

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

function runAgentTask(topicKey) {
  const topic = TOPICS[topicKey];
  const date = new Date().toISOString().split('T')[0];
  
  // Build the agent task
  const task = `Generate a daily content briefing for topic: ${topic.name}

Search these queries and compile results:
${topic.queries.map(q => `- "${q}"`).join('\n')}

For each unique, relevant result (max ${CONFIG.maxItems} items):
1. Search the web for the query
2. Fetch content from the top results
3. Create a brief summary:
   - Headline (1 line)
   - Why it matters (1 sentence)
   - Content angle for X post (suggest a hook/angle)
   - Source URL

Output format:
${topic.emoji} ${topic.name} — ${date}

1. **Headline**
   Why it matters: ...
   Content angle: "..."
   Source: url

2. **Headline**
   ...

After compiling, send the complete briefing to Telegram chat ${CONFIG.telegramTarget} using the message tool.

Be concise. Focus on genuinely newsworthy items. Skip fluff.`;

  // Spawn agent session
  const tmpFile = `/tmp/briefing-task-${Date.now()}.txt`;
  fs.writeFileSync(tmpFile, task);
  
  try {
    console.log(`Spawning agent for ${topic.name}...`);
    const result = execSync(
      `openclaw sessions:spawn --task "${task.replace(/"/g, '\\"')}" --mode run --timeout 300`,
      { encoding: 'utf8', timeout: 320000 }
    );
    console.log(result);
  } catch (e) {
    console.error('Agent spawn failed:', e.message);
  } finally {
    if (fs.existsSync(tmpFile)) fs.unlinkSync(tmpFile);
  }
}

const topic = process.argv[2];
if (!topic || !TOPICS[topic]) {
  console.error('Usage: node briefing-agent.js <ai|tech|web3>');
  process.exit(1);
}

runAgentTask(topic);
