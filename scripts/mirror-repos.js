const { execSync } = require('child_process');
const fs = require('fs');

const PAT = process.env.GITHUB_PAT || (() => { throw new Error('GITHUB_PAT not set'); })();
const SOURCE = '7LayerLabs';
const DEST = 'Milobuilds45';
const TEMP = 'C:\\Users\\derek\\clawd\\temp-mirrors';

const REPOS = [
  'clawd-milo', 'clawd-bobby', 'clawd-wendy', 'clawd-dwight',
  'clawd-anders', 'clawd-dax', 'clawd-remy', 'clawd-tony',
  'milo-hq', 'dbtech-os', 'dbtech45'
];

function run(cmd, opts = {}) {
  try {
    return execSync(cmd, { encoding: 'utf-8', timeout: 60000, ...opts }).trim();
  } catch (e) {
    return e.stderr || e.message;
  }
}

async function createRepo(name) {
  const res = await fetch(`https://api.github.com/user/repos`, {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${PAT}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ name, private: true })
  });
  const data = await res.json();
  if (res.ok) return `Created ${name}`;
  if (data.errors?.[0]?.message?.includes('already exists')) return `${name} already exists`;
  return `Error: ${data.message}`;
}

async function main() {
  if (!fs.existsSync(TEMP)) fs.mkdirSync(TEMP, { recursive: true });

  for (const repo of REPOS) {
    console.log(`\n========== ${repo} ==========`);
    
    // Create on Milobuilds45
    const createResult = await createRepo(repo);
    console.log(`  Create: ${createResult}`);
    
    // Clone bare from 7LayerLabs (using Derek's gh auth)
    const barePath = `${TEMP}\\${repo}.git`;
    if (fs.existsSync(barePath)) fs.rmSync(barePath, { recursive: true });
    
    console.log(`  Cloning from ${SOURCE}/${repo}...`);
    const cloneResult = run(`git clone --bare https://github.com/${SOURCE}/${repo}.git "${barePath}"`);
    
    if (cloneResult.includes('fatal')) {
      console.log(`  FAILED to clone: ${cloneResult}`);
      continue;
    }
    
    // Push mirror to Milobuilds45 using PAT
    console.log(`  Pushing to ${DEST}/${repo}...`);
    const pushResult = run(`git push --mirror https://${PAT}@github.com/${DEST}/${repo}.git`, { cwd: barePath });
    console.log(`  ${pushResult || 'Pushed successfully'}`);
    
    // Cleanup
    fs.rmSync(barePath, { recursive: true });
    console.log(`  DONE`);
  }
  
  // Final cleanup
  if (fs.existsSync(TEMP)) fs.rmSync(TEMP, { recursive: true });
  console.log('\n========== ALL REPOS MIRRORED ==========');
}

main().catch(console.error);
