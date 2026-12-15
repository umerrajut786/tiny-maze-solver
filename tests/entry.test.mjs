import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import { fileURLToPath } from 'node:url';
const root = fileURLToPath(new URL('..', import.meta.url));
const cases = [["2\n3 4\nS..#\n.#..\n..#E\n2 3\nS#E\n.#.\n", "5\n-1\n"], ["1\n1 2\nSE\n", "1\n"]];
test('solves sample and edge cases', () => {
  for (const [input, expected] of cases) {
    const dir = mkdtempSync(join(tmpdir(), 'case-'));
    const inp = join(dir, 'in'), out = join(dir, 'out');
    mkdirSync(inp); mkdirSync(out);
    writeFileSync(join(inp, 'a.in'), input);
    const run = spawnSync('python3', [join(root, 'main.py')], { env: { ...process.env, I: inp, O: out }, encoding: 'utf8' });
    assert.equal(run.status, 0, run.stderr);
    assert.equal(readFileSync(join(out, 'a.out'), 'utf8'), expected);
  }
});
