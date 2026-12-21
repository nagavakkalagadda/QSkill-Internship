const express = require('express');
const bcrypt = require('bcryptjs');
const { v4: uuid } = require('uuid');
const { readDB, writeDB } = require('../db');
const { signToken, authRequired } = require('../middleware/auth');

const router = express.Router();

// POST /api/auth/register — student registration
router.post('/register', async (req, res) => {
  const { usn, name, email, password, department } = req.body;
  if (!usn || !name || !password) return res.status(400).json({ error: 'USN, name and password are required' });
  if (password.length < 6) return res.status(400).json({ error: 'Password must be at least 6 characters' });

  const db = readDB();
  const cleanUsn = String(usn).trim().toUpperCase();
  if (db.users.find(u => u.usn === cleanUsn)) return res.status(409).json({ error: 'USN already registered' });
  if (email && db.users.find(u => u.email && u.email.toLowerCase() === String(email).toLowerCase())) {
    return res.status(409).json({ error: 'Email already registered' });
  }

  const user = {
    id: uuid(),
    usn: cleanUsn,
    name: String(name).trim(),
    email: email ? String(email).trim().toLowerCase() : null,
    password_hash: await bcrypt.hash(password, 10),
    role: 'student',
    department: department ? String(department).trim() : null,
    created_at: new Date().toISOString(),
  };
  db.users.push(user);
  writeDB(db);
  const { password_hash, ...safe } = user;
  const token = signToken(safe);
  res.status(201).json({ user: safe, token });
});

// POST /api/auth/login
router.post('/login', async (req, res) => {
  const { usn, username, password } = req.body;
  const loginId = String(usn || username || '').trim();
  if (!loginId || !password) return res.status(400).json({ error: 'USN/username and password are required' });

  const db = readDB();
  const key = loginId.toUpperCase();
  const user = db.users.find(u => u.usn === key || (u.email && u.email.toLowerCase() === loginId.toLowerCase()));
  if (!user) return res.status(401).json({ error: 'Invalid credentials' });
  const ok = await bcrypt.compare(password, user.password_hash);
  if (!ok) return res.status(401).json({ error: 'Invalid credentials' });

  const { password_hash, ...safe } = user;
  const token = signToken(safe);
  res.json({ user: safe, token });
});

// GET /api/auth/me
router.get('/me', authRequired, (req, res) => {
  const db = readDB();
  const user = db.users.find(u => u.id === req.user.id);
  if (!user) return res.status(404).json({ error: 'User not found' });
  const { password_hash, ...safe } = user;
  res.json(safe);
});

module.exports = router;
