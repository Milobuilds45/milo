async function test() {
  console.log('Testing dbtech45.com Model Counsel...\n');
  const res = await fetch('https://dbtech45.com/api/model-counsel', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      question: 'Say hello in one word.',
      models: ['claude-sonnet', 'gemini-flash', 'gpt-4o', 'grok', 'llama']
    })
  });
  const data = await res.json();
  if (data.success) {
    for (const r of data.responses) {
      console.log(r.error ? `❌ ${r.name}: ${r.error}` : `✅ ${r.name} (${r.latencyMs}ms): "${r.content}"`);
    }
  } else console.log('Error:', data.error);
}
test().catch(console.error);
