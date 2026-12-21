const express = require('express');
const cors = require('cors');
const path = require('path');
const fs = require('fs');

const authRoutes = require('./routes/auth');
const grievanceRoutes = require('./routes/grievances');
const adminRoutes = require('./routes/admin');

const app = express();
const PORT = process.env.PORT || 3000;

// ensure uploads dir exists
const uploadsDir = path.join(__dirname, '..', 'uploads');
if (!fs.existsSync(uploadsDir)) fs.mkdirSync(uploadsDir, { recursive: true });

app.use(cors());
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// API routes
app.use('/api/auth', authRoutes);
app.use('/api/grievances', grievanceRoutes);
app.use('/api/admin', adminRoutes);

// uploads static
app.use('/uploads', express.static(uploadsDir));

// public static (frontend)
const publicDir = path.join(__dirname, '..', 'public');
app.use(express.static(publicDir));

// health
app.get('/api/health', (_req, res) => res.json({ ok: true, batch: 'BATCH 15', guide: 'Mr. NAGARAJ M' }));

// fallback: serve index for non-api routes that accept html
app.get('*', (req, res, next) => {
  if (req.path.startsWith('/api/')) return next();
  const file = path.join(publicDir, req.path);
  if (fs.existsSync(file) && fs.statSync(file).isFile()) return res.sendFile(file);
  // for dashboard deep links, fallback to index
  return res.sendFile(path.join(publicDir, 'index.html'));
});

app.use((err, _req, res, _next) => {
  console.error(err);
  res.status(500).json({ error: 'Internal server error' });
});

app.listen(PORT, () => {
  console.log(`\n  ✓ Online Grievance System — BATCH 15`);
  console.log(`  ✓ Guide: Mr. NAGARAJ M`);
  console.log(`  → http://localhost:${PORT}`);
  console.log(`  → API health: http://localhost:${PORT}/api/health\n`);
});
