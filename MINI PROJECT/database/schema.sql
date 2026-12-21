-- Online Grievance System — BATCH 15 — Relational Schema Reference
-- Guide: Mr. Nagaraj M | Team: 3VC24CS144, 135, 149, 125
-- Target: MySQL / PostgreSQL / SQLite (JSON file is used at runtime; this is the relational equivalent)

-- ============ USERS ============
CREATE TABLE users (
  id            VARCHAR(36) PRIMARY KEY,
  usn           VARCHAR(20) UNIQUE NOT NULL,  -- student USN or 'admin' for admin
  name          VARCHAR(120) NOT NULL,
  email         VARCHAR(120) UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  role          VARCHAR(20) NOT NULL CHECK (role IN ('student','admin')),
  department    VARCHAR(80),
  created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============ GRIEVANCES ============
CREATE TABLE grievances (
  id            VARCHAR(36) PRIMARY KEY,
  ticket_no     VARCHAR(20) UNIQUE NOT NULL,   -- e.g. GRV-2026-0001
  student_id    VARCHAR(36) NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  category      VARCHAR(50) NOT NULL,          -- Academic, Hostel, Transport, Examination, Fees, Library, Ragging, Other
  priority      VARCHAR(20) NOT NULL CHECK (priority IN ('Low','Medium','High','Urgent')),
  subject       VARCHAR(200) NOT NULL,
  description   TEXT NOT NULL,
  status        VARCHAR(20) NOT NULL DEFAULT 'Pending'
                CHECK (status IN ('Pending','In Review','In Progress','Resolved','Rejected','Closed')),
  attachment    VARCHAR(255),                   -- file path if uploaded
  created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  updated_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_grievances_student ON grievances(student_id);
CREATE INDEX idx_grievances_status  ON grievances(status);

-- ============ RESPONSES ============
CREATE TABLE responses (
  id            VARCHAR(36) PRIMARY KEY,
  grievance_id  VARCHAR(36) NOT NULL REFERENCES grievances(id) ON DELETE CASCADE,
  responder_id  VARCHAR(36) NOT NULL REFERENCES users(id),
  message       TEXT NOT NULL,
  created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE INDEX idx_responses_grievance ON responses(grievance_id);

-- ============ STATUS HISTORY ============
CREATE TABLE status_history (
  id            VARCHAR(36) PRIMARY KEY,
  grievance_id  VARCHAR(36) NOT NULL REFERENCES grievances(id) ON DELETE CASCADE,
  old_status    VARCHAR(20),
  new_status    VARCHAR(20) NOT NULL,
  changed_by    VARCHAR(36) REFERENCES users(id),
  created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============ SEED: Admin ============
-- password: admin123 (bcrypt)
-- INSERT INTO users (id, usn, name, email, password_hash, role) VALUES
-- ('admin-001','admin','Administrator','admin@grievance.edu','$2a$10$...hashed...','admin');
