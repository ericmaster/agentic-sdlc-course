import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { TaskBoard, TaskBoardError, LANES } from './task-service.mjs';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const publicDir = path.join(__dirname, '..', 'public');
const board = new TaskBoard();
board.createWorkPackage({ title: 'Definir contrato inicial', assignee: 'Ana' });
const demo = board.createWorkPackage({ title: 'Validar transiciones de carril', assignee: 'Luis' });
board.moveLane(demo.id, 'in_progress');
board.moveLane(demo.id, 'for_review');

function sendJson(res, status, data) {
  res.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8' });
  res.end(JSON.stringify(data));
}

function readBody(req) {
  return new Promise((resolve, reject) => {
    let raw = '';
    req.on('data', (chunk) => {
      raw += chunk;
      if (raw.length > 65536) reject(new Error('Payload too large'));
    });
    req.on('end', () => {
      try { resolve(raw ? JSON.parse(raw) : {}); }
      catch { reject(new Error('JSON inválido')); }
    });
  });
}

const server = http.createServer(async (req, res) => {
  const url = new URL(req.url || '/', 'http://localhost');
  try {
    if (req.method === 'GET' && url.pathname === '/') {
      const html = fs.readFileSync(path.join(publicDir, 'index.html'), 'utf8');
      res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8' });
      return res.end(html);
    }
    if (req.method === 'GET' && url.pathname === '/api/board') {
      const lanes = Object.fromEntries(LANES.map((l) => [l, board.listByLane(l)]));
      return sendJson(res, 200, { lanes });
    }
    if (req.method === 'POST' && url.pathname === '/api/work-packages') {
      const body = await readBody(req);
      const wp = board.createWorkPackage({ title: body.title, assignee: body.assignee });
      return sendJson(res, 201, wp);
    }
    const moveMatch = url.pathname.match(/^\/api\/work-packages\/(WP\d+)\/move$/);
    if (req.method === 'POST' && moveMatch) {
      const body = await readBody(req);
      const wp = board.moveLane(moveMatch[1], body.targetLane);
      return sendJson(res, 200, wp);
    }
    const reopenMatch = url.pathname.match(/^\/api\/work-packages\/(WP\d+)\/reopen$/);
    if (req.method === 'POST' && reopenMatch) {
      const body = await readBody(req);
      const wp = board.reopenWorkPackage(reopenMatch[1], body.reason);
      return sendJson(res, 200, wp);
    }
    return sendJson(res, 404, { error: 'NOT_FOUND' });
  } catch (err) {
    if (err instanceof TaskBoardError) {
      return sendJson(res, 400, { code: err.code, message: err.message });
    }
    return sendJson(res, 500, { code: 'INTERNAL_ERROR', message: err.message });
  }
});

const port = Number(process.env.PORT || 4173);
server.listen(port, '127.0.0.1', () => {
  console.log(`mindsoft-taskboard UI: http://127.0.0.1:${port}`);
});
