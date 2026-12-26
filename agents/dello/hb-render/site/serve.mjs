// The whole site from a side copy, with an older engine folder swapped in when asked.  node serve.mjs <siteRoot> <port> [oldSrcFolder]
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path';
const [root, port, old] = process.argv.slice(2);
const M = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.wgsl': 'text/plain', '.jpg': 'image/jpeg', '.png': 'image/png', '.css': 'text/css', '.svg': 'image/svg+xml' };
http.createServer((q, r) => {
  let u = decodeURIComponent(new URL(q.url, 'http://x').pathname); if (u.endsWith('/')) u += 'index.html';
  let p = path.join(root, u); if (old && u.startsWith('/render/src/')) p = path.join(old, u.slice(12));
  if (!fs.existsSync(p) || fs.statSync(p).isDirectory()) { r.statusCode = 404; return r.end('404'); }
  r.setHeader('content-type', M[path.extname(p)] || 'application/octet-stream'); r.setHeader('cache-control', 'no-store'); fs.createReadStream(p).pipe(r);
}).listen(+port, '127.0.0.1', () => console.log('ready', port, old ? 'old engine' : 'new engine'));
