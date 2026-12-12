import http from "node:http"; import fs from "node:fs"; import path from "node:path";
const root = path.resolve("www");
http.createServer((q, r) => { let p = decodeURIComponent(q.url.split("?")[0]); if (p.endsWith("/")) p += "index.html";
  const f = path.join(root, p); if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end("no"); }
  r.writeHead(200, { "content-type": f.endsWith(".html") ? "text/html; charset=utf-8" : "application/octet-stream", "cache-control": "no-store" }); r.end(fs.readFileSync(f));
}).listen(8847, "127.0.0.1", () => { fs.writeFileSync("server.pid", String(process.pid)); console.log("up", process.pid); });
