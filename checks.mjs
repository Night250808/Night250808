import test from 'node:test';
import assert from 'node:assert/strict';
import { DatabaseSync } from 'node:sqlite';
import { reserve } from './inventory.mjs';
import { board } from './tasks.mjs';

test('prevent overselling and negative orders', () => {
  const db = new DatabaseSync(':memory:');
  db.exec("CREATE TABLE stock(sku, units); INSERT INTO stock VALUES ('USB', 3)");
  assert.equal(reserve(db, 'USB', -1), false);
  assert.equal(reserve(db, 'USB', 3), true);
  assert.equal(reserve(db, 'USB', 1), false);
  db.close();
});

test('validate, create, complete and list tasks', async t => {
  const db = new DatabaseSync(':memory:');
  const handler = board(db).listeners('request')[0];
  async function request(method, url, body = '') {
    const req = { method, url, setEncoding() {}, async *[Symbol.asyncIterator]() { yield body; } };
    const res = { writeHead(status) { this.status = status; }, end(data) { this.data = JSON.parse(data); } };
    await handler(req, res);
    return res;
  }
  assert.equal((await request('POST', '/tasks', ' ')).status, 400);
  assert.equal((await request('POST', '/tasks', 'Check till')).status, 201);
  assert.equal((await request('PATCH', '/tasks/1/done')).status, 200);
  assert.equal((await request('GET', '/tasks')).data[0].done, 1);
  db.close();
});
