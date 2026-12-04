import { spawn, spawnSync } from 'node:child_process';
import { once } from 'node:events';
import { mkdir, mkdtemp } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { createServer } from 'vite';

const args = process.argv.slice(2);
if (args.length > 1 || (args.length === 1 && args[0] !== '--negative-control')) {
  console.error('Usage: node tests/bombadil/run.mjs [--negative-control]');
  process.exit(2);
}

const binary = process.env.BOMBADIL_BIN || 'bombadil';
const version = spawnSync(binary, ['--version'], { encoding: 'utf8', timeout: 5_000 });
if (version.status !== 0 || version.stdout.trim() !== 'bombadil 0.8.0') {
  console.error('Bombadil 0.8.0 is required. Put it on PATH or set BOMBADIL_BIN.');
  process.exit(2);
}

const appRoot = fileURLToPath(new URL('../../', import.meta.url));
const resultRoot = join(appRoot, 'test-results', 'bombadil');
await mkdir(resultRoot, { recursive: true });
const resultDir = await mkdtemp(join(resultRoot, 'ons-'));
const trace = join(resultDir, 'trace.bin');
const spec = fileURLToPath(new URL('./ons-explorer.spec.ts', import.meta.url));
const server = await createServer({
  root: appRoot,
  configFile: join(appRoot, 'vite.bombadil.config.ts'),
  server: { host: '127.0.0.1', port: 4174, strictPort: true }
});

try {
  await server.listen();
  const origin = 'http://127.0.0.1:4174';
  const target = new URL('/explore/', origin);
  target.searchParams.set('bundle', new URL('/__bombadil__/ons/okf-explorer.json', origin).href);
  if (args.includes('--negative-control')) target.searchParams.set('bombadil-negative', '1');
  target.hash = 'dataset/ons-record-0001';

  console.log(`Explorer: ${target.href}\nTrace: ${trace}`);
  const child = spawn(binary, [
    'browser', 'test', '--headless', '--width', '1440', '--height', '900',
    '--time-limit', '60s', '--exit-on-violation', '--output-path', trace, target.href, spec
  ], { cwd: appRoot, stdio: 'inherit' });
  const [code, signal] = await once(child, 'exit');
  if (signal) throw new Error(`Bombadil stopped with ${signal}`);
  process.exitCode = code;
} finally {
  await server.close();
}
