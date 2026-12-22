import { execSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const failures = [];
let commit = 'uncommitted';
try {
  commit = execSync('git rev-parse --short HEAD', { encoding: 'utf8' }).trim();
} catch {
  // ignored outside git repo
}

function walk(dir, out = []) {
  if (!fs.existsSync(dir)) return out;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name === 'node_modules' || entry.name === '.git' || entry.name === '.worktrees') continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(full, out);
    else out.push(full);
  }
  return out;
}

const jsFiles = [...walk('src'), ...walk('test'), ...walk('scripts')].filter((f) => /\.(mjs|js)$/.test(f));

// 1. Sintaxis con node --check
for (const file of jsFiles) {
  try {
    execSync(`node --check "${file}"`, { stdio: 'pipe' });
  } catch (err) {
    failures.push(`SYNTAX (${file}): ${String(err.stderr || err.message).trim()}`);
  }
}

// 2. Prohibir test.skip / test.only
for (const file of walk('test').filter((f) => /\.(mjs|js)$/.test(f))) {
  const txt = fs.readFileSync(file, 'utf8');
  if (/\btest\.(only|skip)\s*\(/.test(txt)) {
    failures.push(`TEST_SKIP_OR_ONLY (${file}): no se permiten tests omitidos o exclusivos`);
  }
}

// 3. Escaneo básico de secretos
for (const file of jsFiles) {
  const txt = fs.readFileSync(file, 'utf8');
  if (/(api[_-]?key|secret|password)\s*[:=]\s*['"][^'"]{8,}['"]/i.test(txt)) {
    failures.push(`POSSIBLE_SECRET (${file}): revisar credencial hardcodeada`);
  }
}

// 4. Suite de pruebas unitarias
try {
  execSync('npm test', { stdio: 'inherit' });
} catch {
  failures.push('TESTS_FAILED: npm test retornó código distinto de cero');
}

console.log('\n--- GATE REPORT ---');
console.log(`commit: ${commit}`);
if (failures.length > 0) {
  console.log('verdict: FAIL');
  for (const f of failures) console.log(`  - ${f}`);
  process.exit(1);
}
console.log('verdict: PASS');
