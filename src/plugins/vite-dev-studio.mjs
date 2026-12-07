import fs from 'node:fs';
import path from 'node:path';

const ALLOWED_EXT = new Set(['.md', '.mdx', '.astro', '.css']);
const ALLOWED_UPLOAD_EXT = new Set(['.png', '.jpg', '.jpeg', '.webp', '.svg', '.gif']);

function resolveSafeProjectFile(rootDir, relPath) {
  if (typeof relPath !== 'string' || !relPath.trim()) return null;
  const cleaned = relPath.replace(/\\/g, '/').replace(/^\/+/, '');
  if (cleaned.includes('..') || !cleaned.startsWith('src/')) return null;
  const abs = path.resolve(rootDir, cleaned);
  if (!abs.startsWith(path.resolve(rootDir, 'src'))) return null;
  if (!ALLOWED_EXT.has(path.extname(abs).toLowerCase())) return null;
  return { abs, cleaned };
}

function readJsonBody(req, maxBytes = 12 * 1024 * 1024) {
  return new Promise((resolve, reject) => {
    const chunks = [];
    let total = 0;
    req.on('data', (chunk) => {
      total += chunk.length;
      if (total > maxBytes) {
        reject(new Error('Payload exceeds limit'));
        req.destroy();
        return;
      }
      chunks.push(chunk);
    });
    req.on('end', () => {
      try {
        const raw = Buffer.concat(chunks).toString('utf8');
        resolve(raw ? JSON.parse(raw) : {});
      } catch (err) {
        reject(err);
      }
    });
    req.on('error', reject);
  });
}

function sendJson(res, status, payload) {
  res.statusCode = status;
  res.setHeader('Content-Type', 'application/json; charset=utf-8');
  res.end(JSON.stringify(payload));
}

export default function viteDevStudioPlugin() {
  return {
    name: 'vd-dev-studio',
    apply: 'serve',
    configureServer(server) {
      const rootDir = server.config.root || process.cwd();

      server.middlewares.use('/__vd_studio/read', (req, res) => {
        if (req.method !== 'GET') return sendJson(res, 405, { ok: false, error: 'Method not allowed' });
        const url = new URL(req.url || '/', 'http://localhost');
        const resolved = resolveSafeProjectFile(rootDir, url.searchParams.get('file') || '');
        if (!resolved || !fs.existsSync(resolved.abs)) {
          return sendJson(res, 400, { ok: false, error: 'Invalid or missing source file' });
        }
        const content = fs.readFileSync(resolved.abs, 'utf8');
        return sendJson(res, 200, { ok: true, file: resolved.cleaned, content });
      });

      server.middlewares.use('/__vd_studio/save', async (req, res) => {
        if (req.method !== 'POST') return sendJson(res, 405, { ok: false, error: 'Method not allowed' });
        try {
          const body = await readJsonBody(req);
          const resolved = resolveSafeProjectFile(rootDir, body.file);
          if (!resolved || !fs.existsSync(resolved.abs)) {
            return sendJson(res, 400, { ok: false, error: 'Invalid source file path' });
          }

          const current = fs.readFileSync(resolved.abs, 'utf8');
          const eol = current.includes('\r\n') ? '\r\n' : '\n';

          let nextContent = null;
          if (typeof body.fullContent === 'string' && body.fullContent.length > 0) {
            nextContent = body.fullContent.replace(/\r?\n/g, eol);
          } else if (typeof body.find === 'string' && typeof body.replace === 'string') {
            const normCurrent = current.replace(/\r\n/g, '\n');
            const normFind = body.find.replace(/\r\n/g, '\n');
            const normReplace = body.replace.replace(/\r\n/g, '\n');
            const parts = normCurrent.split(normFind);
            if (parts.length !== 2) {
              return sendJson(res, 409, {
                ok: false,
                error:
                  parts.length === 1
                    ? 'Target snippet not found verbatim in file.'
                    : 'Target snippet matched multiple locations; open full snippet editor.',
              });
            }
            nextContent = parts.join(normReplace).replace(/\n/g, eol);
          } else {
            return sendJson(res, 400, { ok: false, error: 'Missing patch or fullContent' });
          }

          fs.writeFileSync(resolved.abs, nextContent, 'utf8');
          return sendJson(res, 200, { ok: true, file: resolved.cleaned });
        } catch (err) {
          return sendJson(res, 500, { ok: false, error: err?.message || 'Save failed' });
        }
      });

      server.middlewares.use('/__vd_studio/upload', async (req, res) => {
        if (req.method !== 'POST') return sendJson(res, 405, { ok: false, error: 'Method not allowed' });
        try {
          const body = await readJsonBody(req);
          const rawName = String(body.filename || 'diagram.png');
          const ext = path.extname(rawName).toLowerCase();
          if (!ALLOWED_UPLOAD_EXT.has(ext)) {
            return sendJson(res, 400, { ok: false, error: 'Unsupported image extension' });
          }
          const base = path.basename(rawName, ext).replace(/[^a-zA-Z0-9._-]+/g, '-').replace(/^-+|-+$/g, '') || 'figure';
          const safeName = `${base}-${Date.now().toString(36)}${ext}`;
          const destDir = path.resolve(rootDir, 'public', 'images', 'uploads');
          fs.mkdirSync(destDir, { recursive: true });

          const b64 = String(body.dataUrl || '').replace(/^data:[^;]+;base64,/, '');
          if (!b64) return sendJson(res, 400, { ok: false, error: 'Empty image payload' });
          fs.writeFileSync(path.join(destDir, safeName), Buffer.from(b64, 'base64'));
          return sendJson(res, 200, { ok: true, url: `/images/uploads/${safeName}` });
        } catch (err) {
          return sendJson(res, 500, { ok: false, error: err?.message || 'Upload failed' });
        }
      });
    },
  };
}
