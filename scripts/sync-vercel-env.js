#!/usr/bin/env node
/**
 * Vercel Environment Variable Sync Script
 * 
 * Reads API keys from CREDENTIALS.md and ensures they're set
 * on all Vercel projects. Run after any credential update.
 * 
 * Usage: node scripts/sync-vercel-env.js [--project dbtech45] [--scope milos-projects-b55f88cf]
 */

const { execSync } = require('child_process');
const fs = require('fs');
const path = require('path');

// Read CREDENTIALS.md and extract API keys
function parseCredentials() {
  const credPath = path.join(__dirname, '..', 'CREDENTIALS.md');
  const content = fs.readFileSync(credPath, 'utf-8');
  
  const keys = {};
  const patterns = [
    { name: 'ANTHROPIC_API_KEY', regex: /\*\*Anthropic:\*\*\s*(\S+)/ },
    { name: 'OPENAI_API_KEY', regex: /\*\*OpenAI Platform:\*\*\s*(\S+)/ },
    { name: 'GOOGLE_API_KEY', regex: /\*\*Gemini:\*\*\s*(\S+)/ },
    { name: 'XAI_API_KEY', regex: /\*\*xAI\/Grok:\*\*\s*(\S+)/ },
    { name: 'GROQ_API_KEY', regex: /\*\*Groq \(Llama\):\*\*\s*(\S+)/ },
    { name: 'ELEVENLABS_API_KEY', regex: /\*\*ElevenLabs:\*\*\s*(\S+)/ },
    { name: 'POLYGON_API_KEY', regex: /\*\*Polygon:\*\*\s*(\S+)/ },
    { name: 'ALPHA_VANTAGE_API_KEY', regex: /\*\*Alpha Vantage:\*\*\s*(\S+)/ },
  ];

  for (const { name, regex } of patterns) {
    const match = content.match(regex);
    if (match) keys[name] = match[1];
  }

  return keys;
}

// Check what's set on Vercel
function getVercelEnv(project, scope) {
  try {
    const cmd = `vercel env ls ${scope ? `--scope ${scope}` : ''} 2>&1`;
    const output = execSync(cmd, { cwd: project, encoding: 'utf-8' });
    return output;
  } catch (e) {
    return '';
  }
}

// Set env var on Vercel
function setVercelEnv(project, name, value, scope) {
  try {
    const cmd = `echo ${value} | vercel env add ${name} production ${scope ? `--scope ${scope}` : ''} 2>&1`;
    const output = execSync(cmd, { cwd: project, encoding: 'utf-8' });
    console.log(`  ✅ ${name} set`);
    return true;
  } catch (e) {
    // Might already exist, try to remove and re-add
    try {
      execSync(`vercel env rm ${name} production -y ${scope ? `--scope ${scope}` : ''} 2>&1`, { cwd: project, encoding: 'utf-8' });
      const cmd = `echo ${value} | vercel env add ${name} production ${scope ? `--scope ${scope}` : ''} 2>&1`;
      execSync(cmd, { cwd: project, encoding: 'utf-8' });
      console.log(`  ✅ ${name} updated`);
      return true;
    } catch (e2) {
      console.log(`  ❌ ${name} failed: ${e2.message}`);
      return false;
    }
  }
}

// Main
const keys = parseCredentials();
console.log(`\n🔑 Found ${Object.keys(keys).length} API keys in CREDENTIALS.md\n`);

for (const [name, value] of Object.entries(keys)) {
  console.log(`  ${name}: ${value.substring(0, 8)}...${value.substring(value.length - 4)}`);
}

// If --project flag, sync to that project
const args = process.argv.slice(2);
const projectIdx = args.indexOf('--project');
const scopeIdx = args.indexOf('--scope');

if (projectIdx !== -1) {
  const project = args[projectIdx + 1];
  const scope = scopeIdx !== -1 ? args[scopeIdx + 1] : undefined;
  console.log(`\n📦 Syncing to project: ${project}${scope ? ` (scope: ${scope})` : ''}\n`);
  
  for (const [name, value] of Object.entries(keys)) {
    setVercelEnv(project, name, value, scope);
  }
  console.log('\n✅ Sync complete\n');
} else {
  console.log('\nUsage: node sync-vercel-env.js --project /path/to/project [--scope team_id]\n');
}
