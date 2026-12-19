// Single-instance prototype for Azure App Service. Localhost by default.
import { DatabaseSync } from 'node:sqlite';
import { createServer } from 'node:http';

export function board(db) {
  db.exec('CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY, title TEXT, done INTEGER DEFAULT 0)');
  return createServer(async (req, res) => {
    function send(status, data) {
      res.writeHead(status, {'Content-Type': 'application/json'});
      res.end(JSON.stringify(data));
    }
    if (req.method === 'GET' && req.url === '/tasks') {
      return send(200, db.prepare('SELECT * FROM tasks ORDER BY done, id').all());
    }
    if (req.method === 'POST' && req.url === '/tasks') {
      let body = '';
      req.setEncoding('utf8');
      for await (const chunk of req) {
        body += chunk;
        if (body.length > 1024) return send(413, 'Request too large');
      }
      const title = body.trim();
      if (!title || title.length > 100) return send(400, 'Use 1–100 characters');
      const result = db.prepare('INSERT INTO tasks(title) VALUES (?)').run(title);
      return send(201, {id: result.lastInsertRowid, title});
    }
    const match = req.url.match(/^\/tasks\/(\d+)\/done$/);
    if (req.method === 'PATCH' && match) {
      const result = db.prepare('UPDATE tasks SET done = 1 WHERE id = ?').run(match[1]);
      if (result.changes) return send(200, 'Completed');
    }
    send(404, 'Unknown task or route');
  });
}

if (import.meta.main) {
  const db = new DatabaseSync(process.env.TASK_DB || 'tasks.db');
  board(db).listen(Number(process.env.PORT || 8080), process.env.HOST || '127.0.0.1');
}
