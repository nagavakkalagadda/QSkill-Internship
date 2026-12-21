const fs = require('fs');
const path = require('path');
const DB_PATH = path.join(__dirname, 'db.json');

function defaultDB() {
  return { users: [], grievances: [], responses: [], history: [], seq: 0 };
}

function readDB() {
  try {
    if (!fs.existsSync(DB_PATH)) {
      const d = defaultDB();
      fs.writeFileSync(DB_PATH, JSON.stringify(d, null, 2));
      return d;
    }
    const raw = fs.readFileSync(DB_PATH, 'utf8');
    const data = JSON.parse(raw);
    if (!data.history) data.history = [];
    if (data.seq === undefined) data.seq = data.grievances.length;
    return data;
  } catch {
    return defaultDB();
  }
}

function writeDB(db) {
  fs.writeFileSync(DB_PATH, JSON.stringify(db, null, 2));
}

module.exports = { readDB, writeDB, DB_PATH };
