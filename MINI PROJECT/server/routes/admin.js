const express = require('express');
const { readDB } = require('../db');
const { authRequired, roleGuard } = require('../middleware/auth');

const router = express.Router();

// GET /api/admin/stats — admin only
router.get('/stats', authRequired, roleGuard('admin'), (req, res) => {
  const db = readDB();
  const total = db.grievances.length;
  const byStatus = {};
  const byCategory = {};
  const byPriority = {};
  for (const g of db.grievances) {
    byStatus[g.status] = (byStatus[g.status] || 0) + 1;
    byCategory[g.category] = (byCategory[g.category] || 0) + 1;
    byPriority[g.priority] = (byPriority[g.priority] || 0) + 1;
  }
  const recent = [...db.grievances].sort((a, b) => new Date(b.created_at) - new Date(a.created_at)).slice(0, 5);
  res.json({
    total,
    totalStudents: db.users.filter(u => u.role === 'student').length,
    byStatus,
    byCategory,
    byPriority,
    recent,
    pending: byStatus['Pending'] || 0,
    resolved: byStatus['Resolved'] || 0,
  });
});

// GET /api/admin/users — list students
router.get('/users', authRequired, roleGuard('admin'), (req, res) => {
  const db = readDB();
  const users = db.users.filter(u => u.role === 'student').map(({ password_hash, ...rest }) => rest);
  res.json(users);
});

module.exports = router;
