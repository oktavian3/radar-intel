#!/usr/bin/env node
/**
 * Daily Content Briefing Workflow
 * 
 * CRON 1: 07:00 Asia/Jakarta - AI Brief
 * CRON 2: 08:30 Asia/Jakarta - Tech Brief  
 * CRON 3: 09:30 Asia/Jakarta - Web3 Brief
 * 
 * Each job searches web, summarizes, generates X content angles, sends to Telegram
 */

const { execSync } = require('child_process');
const path = require('path');

// Configuration
const CONFIG = {
  telegramTarget: '689404460',
  maxItems: 10,
  maxCharsPerFetch: 800
};

// Topic configurations
const TOPICS = {
  ai: {
    emoji: '🕖',
    name: 'AI BRIEF',
    queries: [
      'AI news today',
      'new AI tools 2025',
      'Claude ChatGPT Gemini update today'
    ]
  },
  tech: {
    emoji: '🖥',
    name: 'TECH BRIEF',
    queries: [
      'tech news today',
      'new laptop smartphone launch 2025',
      'hardware chip RAM GPU update today'
    ]
  },
  web3: {
    emoji: '🔗',
    name: 'WEB3 BRIEF',
    queries: [
      'crypto news today',
      'DeFi update today',
      'L2 Ethereum Solana news today'
    ]
  }
};

/**
 * Run web search using OpenClaw CLI
 */
function webSearch(query, limit = 5) {
  try {
    const result = execSync(
      `openclaw web-search "${query.replace(/"/g, '\\"')}" --limit ${limit} --json`,
      { encoding: 'utf8', timeout: 30000 }
    );
    return JSON.parse(result);
  } catch (e) {
    console.error(`Search failed for "${query}":`, e.message);
    return [];
  }
}

/**
 * Fetch and extract content from URL
 */
function webFetch(url, maxChars = 800) {
  try {
    const result = execSync(
      `openclaw web-fetch "${url}" --max-chars ${maxChars}`,
      { encoding: 'utf8', timeout: 30000 }
    );
    return result.trim();
  } catch (e) {
    console.error(`Fetch failed for ${url}:`, e.message);
    return '';
  }
}

/**
 * Generate content angle for X post using local LLM
 */
function generateContentAngle(title, summary, topic) {
  // Simple rule-based angles - can be enhanced with LLM
  const angles = {
    ai: [
      'Hot take: This changes everything for {use_case}',
      'The AI race just heated up. Here\'s what matters:',
      'This is the AI tool I didn\'t know I needed',
      'Plot twist: {topic} just got interesting',
      'Your AI stack is about to change'
    ],
    tech: [
      'This drop just made my wishlist longer',
      'Hardware nerds, assemble:',
      'The spec sheet that matters this week',
      'Tech Twitter is about to lose it over this',
      'Upgrade season is here'
    ],
    web3: [
      'DeFi degens, eyes on this:',
      'The L2 wars just got spicier',
      'On-chain signal you shouldn\'t ignore',
      'This could flip the narrative',
      'Web3 builders, take notes:'
    ]
  };
  
  const topicAngles = angles[topic] || angles.ai;
  return topicAngles[Math.floor(Math.random() * topicAngles.length)];
}

/**
 * Summarize content into 1 line
 */
function summarizeOneLine(text) {
  // Take first sentence or first 100 chars
  const sentence = text.split(/[.!?]/)[0];
  const summary = sentence.length > 120 
    ? sentence.substring(0, 117) + '...'
    : sentence;
  return summary || 'Key development in the space.';
}

/**
 * Send message to Telegram
 */
function sendToTelegram(message) {
  try {
    // Write message to temp file to avoid shell escaping issues
    const fs = require('fs');
    const tmpFile = `/tmp/brief-${Date.now()}.txt`;
    fs.writeFileSync(tmpFile, message);
    
    execSync(
      `openclaw message send --channel telegram --target ${CONFIG.telegramTarget} --file ${tmpFile}`,
      { timeout: 30000 }
    );
    
    fs.unlinkSync(tmpFile);
    console.log('Brief sent successfully');
  } catch (e) {
    console.error('Failed to send Telegram message:', e.message);
  }
}

/**
 * Build and send briefing for a topic
 */
async function buildBrief(topicKey) {
  const topic = TOPICS[topicKey];
  const date = new Date().toISOString().split('T')[0];
  
  let brief = `${topic.emoji} ${topic.name} — ${date}\n\n`;
  
  const items = [];
  const seenUrls = new Set();
  
  // Search across all queries
  for (const query of topic.queries) {
    if (items.length >= CONFIG.maxItems) break;
    
    console.log(`Searching: ${query}`);
    const results = webSearch(query, 3);
    
    for (const result of results) {
      if (items.length >= CONFIG.maxItems) break;
      if (seenUrls.has(result.url)) continue;
      
      seenUrls.add(result.url);
      
      // Fetch content for better summary
      console.log(`Fetching: ${result.url}`);
      const content = webFetch(result.url, CONFIG.maxCharsPerFetch);
      
      const headline = result.title || 'Untitled';
      const whyItMatters = summarizeOneLine(content || result.snippet || 'No summary available');
      const contentAngle = generateContentAngle(headline, whyItMatters, topicKey);
      
      items.push({
        headline,
        whyItMatters,
        contentAngle,
        url: result.url
      });
    }
  }
  
  // Format items
  if (items.length === 0) {
    brief += '_No major updates today._\n';
  } else {
    items.forEach((item, i) => {
      brief += `${i + 1}. **${item.headline}**\n`;
      brief += `   Why it matters: ${item.whyItMatters}\n`;
      brief += `   Content angle: "${item.contentAngle}"\n`;
      brief += `   Source: ${item.url}\n\n`;
    });
  }
  
  console.log(brief);
  sendToTelegram(brief);
}

// Main execution
const topic = process.argv[2];
if (!topic || !TOPICS[topic]) {
  console.error('Usage: node daily-brief.js <ai|tech|web3>');
  process.exit(1);
}

buildBrief(topic);
