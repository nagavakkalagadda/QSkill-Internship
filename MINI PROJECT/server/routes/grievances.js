const express = require('express');
const { v4: uuid } = require('uuid');
const path = require('path');
const multer = require('multer');
const { readDB, writeDB } = require('../db');
const { authRequired, roleGuard } = require('../middleware/auth');

const router = express.Router();

// file upload (optional attachment)
const upload = multer({
  dest: path.join(__dirname, '..', 'uploads'),
  limits: { fileSize: 5 * 1024 * 1024 },
  fileFilter: (_req, file, cb) => {
    const ok = /^(image|application|text)\//.test(file.mimetype);
    cb(null, ok);
  }
});

function ticketNo(seq) {
  return `GRV-2026-${String(seq).padStart(4, '0')}`;
}

const VALID_STATUS = ['Pending', 'In Review', 'In Progress', 'Resolved', 'Rejected', 'Closed'];
const VALID_PRIORITY = ['Low', 'Medium', 'High', 'Urgent'];
const VALID_CATEGORY = ['Academic', 'Hostel', 'Transport', 'Examination', 'Fees', 'Library', 'Ragging', 'Infrastructure', 'Other'];

// GET /api/grievances — list (student: own, admin: all) with filters
router.get('/', authRequired, (req, res) => {
  const db = readDB();
  let list = db.grievances.slice();
  if (req.user.role === 'student') list = list.filter(g => g.student_id === req.user.id);

  const { status, category, priority, q } = req.query;
  if (status) list = list.filter(g => g.status === status);
  if (category) list = list.filter(g => g.category === category);
  if (priority) list = list.filter(g => g.priority === priority);
  if (q) {
    const term = String(q).toLowerCase();
    list = list.filter(g =>
      g.ticket_no.toLowerCase().includes(term) ||
      g.subject.toLowerCase().includes(term) ||
      g.description.toLowerCase().includes(term)
    );
  }
  list.sort((a, b) => new Date(b.created_at) - new Date(a.created_at));
  // enrich with student name
  const out = list.map(g => {
    const s = db.users.find(u => u.id === g.student_id);
    return { ...g, student_name: s ? s.name : '—', student_usn: s ? s.usn : '—' };
  });
  res.json(out);
});

// POST /api/grievances — create (student)
router.post('/', authRequired, roleGuard('student'), upload.single('attachment'), (req, res) => {
  const { category, priority, subject, description } = req.body;
  if (!subject || !description) return res.status(400).json({ error: 'Subject and description are required' });
  if (category && !VALID_CATEGORY.includes(category)) return res.status(400).json({ error: 'Invalid category' });
  if (priority && !VALID_PRIORITY.includes(priority)) return res.status(400).json({ error: 'Invalid priority' });

  const db = readDB();
  db.seq += 1;
  const g = {
    id: uuid(),
    ticket_no: ticketNo(db.seq),
    student_id: req.user.id,
    category: category || 'Other',
    priority: priority || 'Medium',
    subject: String(subject).trim(),
    description: String(description).trim(),
    status: 'Pending',
    attachment: req.file ? `/uploads/${req.file.filename}` : null,
    attachment_original: req.file ? req.file.originalname : null,
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString(),
  };
  db.grievances.push(g);
  db.history.push({ id: uuid(), grievance_id: g.id, old_status: null, new_status: 'Pending', changed_by: req.user.id, created_at: g.created_at });
  writeDB(db);
  res.status(201).json(g);
});

// GET /api/grievances/:id
router.get('/:id', authRequired, (req, res) => {
  const db = readDB();
  const g = db.grievances.find(x => x.id === req.params.id);
  if (!g) return res.status(404).json({ error: 'Grievance not found' });
  if (req.user.role === 'student' && g.student_id !== req.user.id) return res.status(403).json({ error: 'Forbidden' });
  const s = db.users.find(u => u.id === g.student_id);
  const responses = db.responses.filter(r => r.grievance_id === g.id).sort((a, b) => new Date(a.created_at) - new Date(b.created_at));
  const history = db.history.filter(h => h.grievance_id === g.id).sort((a, b) => new Date(a.created_at) - new Date(b.created_at));
  res.json({ ...g, student_name: s ? s.name : '—', student_usn: s ? s.usn : '—', responses, history });
});

// PUT /api/grievances/:id/status — admin only
router.put('/:id/status', authRequired, roleGuard('admin'), (req, res) => {
  const { status } = req.body;
  if (!VALID_STATUS.includes(status)) return res.status(400).json({ error: `Invalid status. Allowed: ${VALID_STATUS.join(', ')}` });
  const db = readDB();
  const g = db.grievances.find(x => x.id === req.params.id);
  if (!g) return res.status(404).json({ error: 'Grievance not found' });
  const old = g.status;
  g.status = status;
  g.updated_at = new Date().toISOString();
  db.history.push({ id: uuid(), grievance_id: g.id, old_status: old, new_status: status, changed_by: req.user.id, created_at: g.updated_at });
  writeDB(db);
  res.json(g);
});

// POST /api/grievances/:id/response — admin
router.post('/:id/response', authRequired, roleGuard('admin'), (req, res) => {
  const { message } = req.body;
  if (!message || !String(message).trim()) return res.status(400).json({ error: 'Response message is required' });
  const db = readDB();
  const g = db.grievances.find(x => x.id === req.params.id);
  if (!g) return res.status(404).json({ error: 'Grievance not found' });
  const r = { id: uuid(), grievance_id: g.id, responder_id: req.user.id, responder_name: req.user.name, message: String(message).trim(), created_at: new Date().toISOString() };
  db.responses.push(r);
  writeDB(db);
  res.status(201).json(r);
});

// GET /api/grievances/:id/responses
router.get('/:id/responses', authRequired, (req, res) => {
  const db = readDB();
  const g = db.grievances.find(x => x.id === req.params.id);
  if (!g) return res.status(404).json({ error: 'Grievance not found' });
  if (req.user.role === 'student' && g.student_id !== req.user.id) return res.status(403).json({ error: 'Forbidden' });
  const list = db.responses.filter(r => r.grievance_id === g.id).sort((a, b) => new Date(a.created_at) - new Date(b.created_at));
  res.json(list);
});

module.exports = router;
