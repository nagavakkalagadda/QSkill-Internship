const bcrypt = require('bcryptjs');
const crypto = require('crypto');

// Create an opaque session token bound to the pad's PIN hash.
// Format: <base64(payload)>.<hmac-sha256>
function createSession(path, pinHash) {
  const payload = Buffer.from(JSON.stringify({
    path,
    exp: Date.now() + 1000 * 60 * 60 * 24 // 24h session
  })).toString('base64');
  const sig = crypto.createHmac('sha256', pinHash).update(payload).digest('base64');
  return payload + '.' + sig;
}

function verifySession(token, pinHash) {
  if (!token || !pinHash) return false;
  const parts = token.split('.');
  if (parts.length !== 2) return false;
  const [payload, sig] = parts;
  const expected = crypto.createHmac('sha256', pinHash).update(payload).digest('base64');
  // constant-time compare
  try {
    if (!crypto.timingSafeEqual(Buffer.from(sig), Buffer.from(expected))) return false;
  } catch {
    return false;
  }
  try {
    const data = JSON.parse(Buffer.from(payload, 'base64').toString());
    if (Date.now() > data.exp) return false;
    return true;
  } catch {
    return false;
  }
}

async function verifyPin(pin, pinHash) {
  return bcrypt.compare(String(pin), pinHash);
}

function hashPin(pin) {
  return bcrypt.hashSync(String(pin), 10);
}

module.exports = { createSession, verifySession, verifyPin, hashPin };