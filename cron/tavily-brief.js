#!/usr/bin/env node
require('dotenv').config({ path: '/root/.openclaw/workspace/.env.local' });
const axios = require('axios');
const { execSync } = require('child_process');
const fs = require('fs');

const TAVILY_KEY = process.env.TAVILY_API_KEY;
const TELEGRAM_TARGET = '689404460';
const KIMI_KEY = process.env.KIMI_API_KEY;
const KIMI_URL = 'https://api.moonshot.cn/v1';

const TOPICS = {
  ai: { emoji: '🕖', name: 'AI BRIEF', queries: ['AI news today', 'new AI tools launched today', 'Claude ChatGPT Gemini update today'] },
  tech: { emoji: '🖥️', name: 'TECH BRIEF', queries: ['tech news today', 'new laptop smartphone launch today', 'hardware chip GPU update today'] },
  web3: { emoji: '🔗', name: 'WEB3 BRIEF', queries: ['crypto news today', 'DeFi update today', 'L2 Ethereum Solana news today'] }
};

async function tavilySearch(query) {
  try {
    const res = await axios.post('https://api.tavily.com/search', {
      api_key: TAVILY_KEY, query, search_depth: 'basic', max_results: 4, days: 1
    });
    return res.data.results || [];
  } catch (e) {
    console.error('Tavily failed:', e.message);
    return [];
  }
}

async function generateAngle(headline, content) {
  const prompt = 'Write a punchy X post hook for this news. Max 15 words. No hashtags. No emojis. Direct CT-native tone. Headline: ' + headline + ' Context: ' + (content || '').substring(0, 200);
  try {
    const res = await axios.post(KIMI_URL + '/chat/completions', {
      model: 'kimi-k2.5',
      max_tokens: 80,
      messages: [{ role: 'user', content: prompt }]
    }, {
      headers: { 'Authorization': 'Bearer ' + KIMI_KEY, 'Content-Type': 'application/json' }
    });
    return res.data.choices[0].message.content.trim();
  } catch (e) {
    return headline;
  }
}

function sendToTelegram(message) {
  execSync('openclaw message send --channel telegram --target ' + TELEGRAM_TARGET + ' --message ' + JSON.stringify(message), { shell: true });
}

async function buildBrief(topicKey) {
  const topic = TOPICS[topicKey];
  const date = new Date().toISOString().split('T')[0];
  const seenUrls = new Set();
  const items = [];

  for (const query of topic.queries) {
    if (items.length >= 8) break;
    console.log('Searching: ' + query);
    const results = await tavilySearch(query);
    for (const r of results) {
      if (items.length >= 8) break;
      if (seenUrls.has(r.url)) continue;
      seenUrls.add(r.url);
      const angle = await generateAngle(r.title, r.content);
      const whyItMatters = (r.content || r.snippet || '-').split(/[.!?]/)[0].substring(0, 150);
      items.push({ headline: r.title, whyItMatters, angle, url: r.url });
    }
  }

  let brief = topic.emoji + ' ' + topic.name + ' - ' + date + '\n\n';
  if (items.length === 0) {
    brief += 'No major updates today.';
  } else {
    items.forEach((item, i) => {
      brief += (i + 1) + '. ' + item.headline + '\n';
      brief += '   Why it matters: ' + item.whyItMatters + '\n';
      brief += '   Content angle: "' + item.angle + '"\n';
      brief += '   Source: ' + item.url + '\n\n';
    });
  }

  console.log(brief);
  sendToTelegram(brief);
  console.log('Done.');
}

const topic = process.argv[2];
if (!topic || !TOPICS[topic]) {
  console.error('Usage: node tavily-brief.js <ai|tech|web3>');
  process.exit(1);
}

buildBrief(topic);
