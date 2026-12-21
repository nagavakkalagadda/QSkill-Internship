# Online Grievance System — BATCH 15

> **"Student complaints may be difficult to track when submitted through informal channels."**
> **Solution:** An online grievance system with complaint registration, status tracking and administrator response.

| Field | Details |
|-------|---------|
| **Batch** | BATCH 15 |
| **Guide** | Mr. NAGARAJ .M |
| **Date** | 09/19/2026 |
| **Section** | C |

| Sl. | USN | Name |
|-----|-----|------|
| 1 | 3VC24CS144 | V. NAGA PHANENDRA |
| 2 | 3VC24CS135 | SUMANTH GODINAL |
| 3 | 3VC24CS149 | VINAY REDDY.B |
| 4 | 3VC24CS125 | SHARANA BASAVARAJ |

---

## Architecture

```
MINI PROJECT/
├── server/
│   ├── server.js          # Express app + static serving
│   ├── seed.js            # Seed demo users & grievances
│   ├── middleware/auth.js # JWT auth & role guard
│   ├── routes/
│   │   ├── auth.js        # register / login / me
│   │   ├── grievances.js  # CRUD for grievances
│   │   └── admin.js       # admin actions + stats
│   └── db.json            # JSON file database (auto-created)
├── public/
│   ├── index.html         # 3D Minimalistic Login
│   ├── register.html      # Registration
│   ├── student/dashboard.html
│   ├── admin/dashboard.html
│   ├── css/style.css      # 3D glassmorphism + minimal design
│   └── js/
│       ├── auth.js
│       ├── student.js
│       └── admin.js
├── database/schema.sql    # Relational schema reference
└── package.json
```

## Quick Start

```bash
npm install
npm run seed   # create admin + demo student accounts
npm run dev    # http://localhost:3000
```

### Demo Accounts (after seeding)

| Role | USN / Username | Password |
|------|----------------|----------|
| Admin | `admin` | `admin123` |
| Student | `3VC24CS144` | `student123` |
| Student | `3VC24CS135` | `student123` |

- Any new student can **Register** from the login page — USN is the username.
- Admin account is pre-created and cannot self-register.

## Features

- **Student:** Register, Login, File grievance (category, priority, description, attachment), Track status timeline, View admin responses, Dashboard stats, Search & filter.
- **Admin:** Secure login, View all grievances, Filter by status/category/priority, Update status, Respond to grievance, Analytics overview.
- **System:** JWT auth, Role-based access, File uploads, JSON persistence, REST API.

## API Overview

| Method | Endpoint | Auth | Description |
|--------|----------|------|-------------|
| POST | /api/auth/register | — | Register student |
| POST | /api/auth/login | — | Login (student/admin) |
| GET | /api/auth/me | JWT | Current user |
| GET | /api/grievances | JWT | List (own for student, all for admin) |
| POST | /api/grievances | JWT (student) | Create grievance |
| GET | /api/grievances/:id | JWT | Grievance detail |
| PUT | /api/grievances/:id/status | JWT (admin) | Update status |
| POST | /api/grievances/:id/response | JWT (admin) | Add response |
| GET | /api/grievances/:id/responses | JWT | List responses |
| GET | /api/admin/stats | JWT (admin) | Dashboard stats |

## Design — 3D Minimalistic Login

- Deep gradient + blurred 3D floating orbs & cubes (pure CSS 3D)
- Glassmorphism card with layered depth & soft shadows
- Inter / Outfit typography, minimal palette
- Subtle parallax on mouse move, focus glow
- Fully responsive
