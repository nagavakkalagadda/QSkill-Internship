const fs = require('fs');
const path = require('path');

const DATA_DIR = path.join(__dirname, '..', 'data');
const PADS_FILE = path.join(DATA_DIR, 'pads.json');

// Ensure data dir exists
if (!fs.existsSync(DATA_DIR)) fs.mkdirSync(DATA_DIR, { recursive: true });

function loadPads() {
  if (!fs.existsSync(PADS_FILE)) return {};
  try {
    return JSON.parse(fs.readFileSync(PADS_FILE, 'utf8'));
  } catch {
    return {};
  }
}

function savePads(pads) {
  fs.writeFileSync(PADS_FILE, JSON.stringify(pads, null, 2));
}

function getPad(path) {
  const pads = loadPads();
  return pads[path] || null;
}

function setPad(path, data) {
  const pads = loadPads();
  pads[path] = data;
  savePads(pads);
}

function deletePad(path) {
  const pads = loadPads();
  delete pads[path];
  savePads(pads);
}

module.exports = { getPad, setPad, deletePad };