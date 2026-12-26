const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const lesson = fs.readFileSync(
  path.join(
    root,
    'src/content/docs/03-advanced-http-realtime/03-05-llm-streaming-patterns.mdx',
  ),
  'utf8',
);
const code = lesson.match(/```typescript\n([\s\S]*?)```/)[1];
// Transpile the actual hook with esbuild from the site's pnpm installation.
const modules = path.join(root, 'node_modules/.pnpm');
const packageDir = fs
  .readdirSync(modules)
  .find((name) => name.startsWith('esbuild@'));
assert(packageDir, 'Install the site dependencies with pnpm first');
const esbuild = require(path.join(modules, packageDir, 'node_modules/esbuild'));
const js = esbuild.transformSync(code, {
  loader: 'ts',
  target: 'es2022',
  format: 'cjs',
}).code;

// Keep the hook's state and cleanup callback observable without mounting a DOM.
let state, unmount, nextReader;
const errors = [];
const react = {
  useState(initial) {
    state = initial;
    return [
      state,
      (update) => {
        state = typeof update === 'function' ? update(state) : update;
      },
    ];
  },
  useRef: (current) => ({ current }),
  useEffect(effect) {
    unmount = effect();
  },
};
async function fetch(url, { signal }) {
  const reader = nextReader;
  reader.signal = signal;
  return { ok: true, body: { getReader: () => reader } };
}
const hook = new Function(
  'require',
  'fetch',
  'console',
  js + '; return useLLMStream();',
)(
  (name) => {
    assert.equal(name, 'react');
    return react;
  },
  fetch,
  { error: (...args) => errors.push(args) },
);
const encoder = new TextEncoder();
function reader(bytes) {
  let i = 0;
  return {
    async read() {
      return i < bytes.length
        ? { done: false, value: bytes[i++] }
        : { done: true };
    },
    async cancel() {
      this.cancelled = true;
    },
    releaseLock() {
      this.released = true;
    },
  };
}
function checkClosed(r) {
  assert(r.cancelled && r.released);
  assert.equal(state.isStreaming, false);
}
async function run() {
  const all = encoder.encode('data: {"token":"한글\\n줄"}\n\ndata: [DONE]\n\n');
  nextReader = reader(Array.from(all, (b) => new Uint8Array([b])));
  await hook.startStream('x');
  assert.equal(state.text, '한글\n줄');
  assert.equal(state.completed, true);
  assert.equal(errors.length, 0);
  checkClosed(nextReader);

  nextReader = reader([
    encoder.encode(
      'event: generation_error\ndata: {"error":"generation_failed"}\n\n',
    ),
  ]);
  await hook.startStream('x');
  assert.equal(state.text, '');
  assert.equal(state.completed, false);
  assert.equal(errors.length, 1);
  checkClosed(nextReader);

  nextReader = reader([encoder.encode('data: {"token":"부분 응답"}\n\n')]);
  await hook.startStream('x');
  assert.equal(state.text, '부분 응답');
  assert.equal(state.completed, false);
  assert.equal(errors.length, 2);
  checkClosed(nextReader);

  // Simulate a reader that delivers a late token even after its signal is aborted.
  const old = reader([]);
  const pending = Promise.withResolvers();
  old.read = () => pending.promise;
  nextReader = old;
  const stale = hook.startStream('old');
  await Promise.resolve();
  nextReader = reader([
    encoder.encode('data: {"token":"새 응답"}\n\ndata: [DONE]\n\n'),
  ]);
  await hook.startStream('new');
  assert(old.signal.aborted);
  pending.resolve({
    done: false,
    value: encoder.encode('data: {"token":"이전 응답"}\n\n'),
  });
  await stale;
  assert.equal(state.text, '새 응답');
  assert.equal(state.completed, true);
  checkClosed(old);
  checkClosed(nextReader);

  for (const stop of [hook.cancelStream, unmount]) {
    nextReader = reader([all]);
    const stream = hook.startStream('stop');
    stop();
    await stream;
    assert(nextReader.signal.aborted);
    assert.equal(state.text, '');
    assert.equal(state.completed, false);
    checkClosed(nextReader);
  }
  assert.equal(errors.length, 2);
  console.log(
    'PASS extracted React hook: byte splits, completion, errors, premature EOF, overlapping streams, cancellation, unmount and reader cleanup',
  );
}
run().catch((e) => {
  console.error(e);
  process.exitCode = 1;
});
