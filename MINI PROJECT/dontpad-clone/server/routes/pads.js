const express = require('express');
const router = express.Router();
const { getPad, setPad, deletePad } = require('../db');
const { verifySession, verifyPin } = require('../middleware/auth');
const { upload } = require('../uploads');

// POST /:path  -> create or update a pad
router.post('/:path', upload.none(), async (req, res) => {
  const path = req.params.path;
  const { text, lastModified, force, pin } = req.body;
  const existing = getPad(path);

  // Creating a brand-new pad: require a PIN
  if (!existing) {
    if (!pin || !/^\d{4,8}$/.test(String(pin))) {
      return res.status(400).json({ error: 'pin-required', message: 'A 4-8 digit PIN is required to create a pad.' });
    }
    const { hashPin, createSession } = require('../middleware/auth');
    const pinHash = hashPin(pin);
    const record = {
      body: text || '',
      lastModified: Date.now(),
      pinHash,
      files: [],
      createdAt: Date.now()
    };
    setPad(path, record);
    return res.json({ lastModified: record.lastModified, session: createSession(path, pinHash) });
  }

  // Existing pad: verify PIN (or valid session token)
  const token = req.body.session || req.headers['x-session-token'];
  const ok = token && verifySession(token, existing.pinHash);
  const pinOk = pin && verifyPin(pin, existing.pinHash);
  if (!ok && !pinOk) {
    return res.status(401).json({ error: 'unauthorized', message: 'PIN required to edit this pad.' });
  }

  // Optimistic concurrency: compare lastModified
  if (lastModified && Number(lastModified) !== existing.lastModified && !force) {
    return res.status(400).json({ error: 'update-timestamp-mismatch', expected: true });
  }

  setPad(path, { ...existing, body: text || '', lastModified: Date.now() });
  res.json({ lastModified: existing.lastModified });
});

// GET /:path.body.json -> read pad state
router.get('/:path.body.json', (req, res) => {
  const path = req.params.path;
  const pad = getPad(path);
  const clientTs = Number(req.query.lastModified || 0);
  if (!pad) {
    return res.json({ changed: false, body: null, ads: false });
  }
  const changed = pad.lastModified > clientTs;
  res.json({
    changed,
    body: changed ? pad.body : null,
    lastModified: pad.lastModified,
    ads: false,
    files: pad.files || []
  });
});

// GET /:path.menu.json -> related links (kept simple: empty)
router.get('/:path.menu.json', (req, res) => {
  res.json([]);
});

// GET /:path/pin -> check if a pad exists (no secret leak)
router.get('/:path/pin', (req, res) => {
  const pad = getPad(req.params.path);
  res.json({ exists: !!pad });
});

// POST /:path/file -> upload a file to a pad (requires PIN)
router.post('/:path/file', upload.single('file'), async (req, res) => {
  const path = req.params.path;
  const pad = getPad(path);
  if (!pad) return res.status(404).json({ error: 'not-found' });
  const token = req.body.session || req.headers['x-session-token'];
  const pin = req.body.pin;
  const ok = (token && verifySession(token, pad.pinHash)) || (pin && verifyPin(pin, pad.pinHash));
  if (!ok) return res.status(401).json({ error: 'unauthorized' });
  if (!req.file) return res.status(400).json({ error: 'no-file' });

  const file = {
    id: require('crypto').randomBytes(6).toString('hex'),
    originalName: req.file.originalname,
    filename: req.file.filename,
    mimetype: req.file.mimetype,
    size: req.file.size,
    uploadedAt: Date.now()
  };
  pad.files = pad.files || [];
  pad.files.push(file);
  setPad(path, pad);
  res.json({ file });
});

// DELETE /:path/file/:fileId -> delete a file (requires PIN)
router.delete('/:path/file/:fileId', async (req, res) => {
  const path = req.params.path;
  const pad = getPad(path);
  if (!pad) return res.status(404).json({ error: 'not-found' });
  const token = req.body.session || req.headers['x-session-token'];
  const pin = req.body.pin;
  const ok = (token && verifySession(token, pad.pinHash)) || (pin && verifyPin(pin, pad.pinHash));
  if (!ok) return res.status(401).json({ error: 'unauthorized' });
  const idx = (pad.files || []).findIndex(f => f.id === req.params.fileId);
  if (idx === -1) return res.status(404).json({ error: 'not-found' });
  const [removed] = pad.files.splice(idx, 1);
  const fs = require('fs');
  const p = require('path').join(__dirname, '..', 'uploads', removed.filename);
  if (fs.existsSync(p)) fs.unlinkSync(p);
  setPad(path, pad);
  res.json({ ok: true });
});

// DELETE /:path -> delete whole pad (requires PIN)
router.delete('/:path', async (req, res) => {
  const path = req.params.path;
  const pad = getPad(path);
  if (!pad) return res.status(404).json({ error: 'not-found' });
  const token = req.body.session || req.headers['x-session-token'];
  const pin = req.body.pin;
  const ok = (token && verifySession(token, pad.pinHash)) || (pin && verifyPin(pin, pad.pinHash));
  if (!ok) return res.status(401).json({ error: 'unauthorized' });
  deletePad(path);
  res.json({ ok: true });
});

module.exports = router;