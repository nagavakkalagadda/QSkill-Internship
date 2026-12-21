const bcrypt = require('bcryptjs');
const { v4: uuid } = require('uuid');
const { readDB, writeDB } = require('./db');

async function seed() {
  const db = readDB();

  const adminExists = db.users.find(u => u.role === 'admin');
  if (!adminExists) {
    db.users.push({
      id: 'admin-001',
      usn: 'ADMIN',
      name: 'Administrator',
      email: 'admin@grievance.edu',
      password_hash: await bcrypt.hash('admin123', 10),
      role: 'admin',
      department: 'Administration',
      created_at: new Date().toISOString(),
    });
    console.log('Seeded admin → ADMIN / admin123');
  } else {
    console.log('Admin already exists, skipping.');
  }

  const demoStudents = [
    { usn: '3VC24CS144', name: 'V. NAGA PHANENDRA', dept: 'CSE' },
    { usn: '3VC24CS135', name: 'SUMANTH GODINAL', dept: 'CSE' },
    { usn: '3VC24CS149', name: 'VINAY REDDY.B', dept: 'CSE' },
    { usn: '3VC24CS125', name: 'SHARANA BASAVARAJ', dept: 'CSE' },
  ];
  for (const s of demoStudents) {
    if (!db.users.find(u => u.usn === s.usn)) {
      db.users.push({
        id: uuid(),
        usn: s.usn,
        name: s.name,
        email: `${s.usn.toLowerCase()}@student.edu`,
        password_hash: await bcrypt.hash('student123', 10),
        role: 'student',
        department: s.dept,
        created_at: new Date().toISOString(),
      });
      console.log(`Seeded student → ${s.usn} / student123`);
    }
  }

  // demo grievances if none exist
  if (db.grievances.length === 0) {
    const student = db.users.find(u => u.usn === '3VC24CS144');
    if (student) {
      const samples = [
        { category: 'Academic', priority: 'High', subject: 'Issue with internal marks not updated', description: 'My internal assessment marks for Data Structures (3rd sem) are not reflected in the portal even after 2 weeks.', status: 'Pending' },
        { category: 'Hostel', priority: 'Medium', subject: 'Water supply issue in Block B', description: 'Irregular water supply in hostel Block B for the past 4 days. Request to resolve at the earliest.', status: 'In Review' },
        { category: 'Library', priority: 'Low', subject: 'Request for additional reference books', description: 'Request to add latest edition of Operating Systems by Galvin to the library for CSE students.', status: 'Resolved' },
      ];
      for (let i = 0; i < samples.length; i++) {
        db.seq += 1;
        const s = samples[i];
        const g = {
          id: uuid(),
          ticket_no: `GRV-2026-${String(db.seq).padStart(4, '0')}`,
          student_id: student.id,
          category: s.category,
          priority: s.priority,
          subject: s.subject,
          description: s.description,
          status: s.status,
          attachment: null,
          attachment_original: null,
          created_at: new Date(Date.now() - (3 - i) * 86400000).toISOString(),
          updated_at: new Date().toISOString(),
        };
        db.grievances.push(g);
        db.history.push({ id: uuid(), grievance_id: g.id, old_status: null, new_status: s.status, changed_by: student.id, created_at: g.created_at });
        if (s.status === 'Resolved') {
          db.responses.push({
            id: uuid(),
            grievance_id: g.id,
            responder_id: 'admin-001',
            responder_name: 'Administrator',
            message: 'Request approved. Books have been ordered and will be available within 10 days. Thank you for your suggestion.',
            created_at: new Date().toISOString(),
          });
        }
      }
      console.log('Seeded 3 demo grievances.');
    }
  }

  writeDB(db);
  console.log('Seed complete. Run: npm run dev');
}

seed().catch(e => { console.error(e); process.exit(1); });
