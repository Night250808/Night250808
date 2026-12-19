// Reserve stock without allowing two orders to claim the same units.
import { DatabaseSync } from 'node:sqlite';

export function reserve(db, sku, quantity) {
  if (!Number.isSafeInteger(quantity) || quantity < 1) return false;
  const update = db.prepare(
    'UPDATE stock SET units = units - ? WHERE sku = ? AND units >= ?'
  );
  return update.run(quantity, sku, quantity).changes === 1;
}

if (import.meta.main) {
  const db = new DatabaseSync('inventory.db');
  db.exec(`CREATE TABLE IF NOT EXISTS stock (
    sku TEXT PRIMARY KEY, units INTEGER CHECK(units >= 0), minimum INTEGER
  );
  INSERT OR IGNORE INTO stock VALUES ('HDMI', 10, 4), ('USB', 15, 6);`);
  const [sku, quantity] = process.argv.slice(2);
  if (sku) console.log(reserve(db, sku, Number(quantity)) ? 'Reserved' : 'Rejected');
  console.table(db.prepare('SELECT *, units <= minimum AS reorder FROM stock').all());
  db.close();
}
