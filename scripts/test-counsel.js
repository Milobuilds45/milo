const url = 'https://dbtech45-zeta.vercel.app/api/model-counsel';

async function test() {
  console.log('🔥 Firing Model Counsel test...\n');
  const start = Date.now();
  
  const res = await fetch(url, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      question: 'What is the single most underrated skill for entrepreneurs in 2026? Give a sharp, opinionated answer in 2-3 sentences.',
      models: ['claude-opus', 'claude-sonnet', 'gemini-pro', 'gemini-flash', 'gpt-4o', 'grok']
    })
  });

  const data = await res.json();
  console.log(`Total time: ${Date.now() - start}ms\n`);

  if (data.success) {
    for (const r of data.responses) {
      if (r.error) {
        console.log(`❌ ${r.name} — ERROR: ${r.error}`);
      } else {
        console.log(`✅ ${r.name} (${r.latencyMs}ms, ${r.tokens.input + r.tokens.output} tok)`);
        console.log(`   "${r.content}"\n`);
      }
    }
  } else {
    console.log('API Error:', data.error);
  }
}

test().catch(console.error);
