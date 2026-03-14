# MediCore — AI-Powered Healthcare Dashboard

> **A full-stack clinic management system with a premium Soft UI dashboard, role-based access control, appointment scheduling, real-time analytics, and an AI symptom checker.**

---

## 🖥️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3, Flask, Flask-Login |
| Database | MongoDB (via PyMongo) |
| Frontend | Jinja2 Templates, Vanilla CSS (Soft UI / Glassmorphism design system), Chart.js |
| Icons | Phosphor Icons (CDN) |
| Typography | Inter + Outfit (Google Fonts) |
| Auth | Session-based with Flask-Login, bcrypt password hashing |

---

## 👥 User Roles

| Role | Access |
|---|---|
| **Patient** | Book/cancel/reschedule appointments, view health dashboard, AI symptom checker |
| **Doctor** | View today's schedule, appointment history, weekly analytics chart |
| **Receptionist** | Manage all appointments, manage doctors (add/edit/delete), system-wide overview |

---

## 📁 Project Structure

```
medicore/
├── app.py                  # Flask app entry point, routes, context processor
├── config.py               # Environment config (MONGO_URI, SECRET_KEY)
├── database.py             # MongoDB connection
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variable template
│
├── models/
│   ├── user.py             # User model (patient, doctor, receptionist)
│   ├── doctor.py           # Doctor profile model
│   └── appointment.py      # Appointment schema documentation
│
├── routes/
│   ├── auth.py             # Login, register, logout
│   ├── doctors.py          # Doctor CRUD (receptionist only)
│   └── appointments.py     # Book, cancel, reschedule, list endpoints
│
├── utils/
│   └── scheduler.py        # Slot generation & double-booking prevention
│
├── static/
│   ├── css/style.css       # Soft UI / Glassmorphism design system (HSL tokens)
│   └── js/main.js          # Global JS utilities (toast, debounce, date format)
│
└── templates/
    ├── base.html                   # Shared layout: sidebar + glassmorphic navbar
    ├── login.html                  # Split-screen Soft UI login
    ├── register.html               # Patient registration
    ├── profile.html                # Profile settings, security & preferences
    ├── patient_dashboard.html      # Health vitals, appointments, AI checker, chart
    ├── doctor_dashboard.html       # Schedule, stats, weekly bar chart
    ├── receptionist_dashboard.html # System overview, all appointments, doughnut chart
    ├── book_appointment.html       # Doctor + date + dynamic slot picker
    └── manage_doctors.html         # Doctor CRUD table + modals
```

---

## ⚡ Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/xenithic/accidental-programmers_TechBlitz26.git
cd accidental-programmers_TechBlitz26
```

### 2. Create a virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
```bash
copy .env.example .env       # Windows
# cp .env.example .env       # macOS/Linux
```

Edit `.env`:
```env
MONGO_URI=mongodb+srv://<user>:<password>@<cluster>.mongodb.net/<dbname>?retryWrites=true&w=majority
SECRET_KEY=your_random_secret_key_here
```

### 5. Run the application
```bash
python app.py
```

Open `http://127.0.0.1:5000`

---

## 🔑 Default Accounts

On first run, the app auto-creates these staff accounts:

| Role | Email | Password |
|---|---|---|
| Receptionist | `receptionist@clinic.com` | `admin123` |
| Doctor | `doctor1@clinic.com` | `doctor123` |

> **Note:** Patients self-register via the Register page.

---

## 🌐 API Endpoints

### Auth
| Method | Endpoint | Description |
|---|---|---|
| GET/POST | `/auth/login` | Login |
| GET/POST | `/auth/register` | Patient registration |
| GET | `/auth/logout` | Logout |

### Appointments
| Method | Endpoint | Description |
|---|---|---|
| GET/POST | `/appointments/book` | Book an appointment |
| GET | `/appointments/my` | Patient's own appointments |
| GET | `/appointments/doctor` | Doctor's appointments |
| GET | `/appointments/all` | All appointments (receptionist) |
| POST | `/appointments/cancel/<id>` | Cancel an appointment |
| POST | `/appointments/reschedule/<id>` | Reschedule an appointment |
| GET | `/appointments/available-slots/<doctor_id>/<date>` | Get available time slots |

### Doctors (Receptionist only)
| Method | Endpoint | Description |
|---|---|---|
| GET | `/doctors/` | List all doctors |
| POST | `/doctors/add` | Add a new doctor |
| PUT | `/doctors/<id>` | Update doctor profile |
| DELETE | `/doctors/<id>` | Delete doctor |

### Profile & Settings
| Method | Endpoint | Description |
|---|---|---|
| GET | `/profile` | Profile & settings page |
| POST | `/profile/update` | Update name & email |
| POST | `/profile/change-password` | Change password |

---

## 🤖 AI Symptom Checker

The patient dashboard includes a client-side **AI Symptom Checker**:
- User types symptoms (e.g., *"chest pain"*, *"headache"*, *"skin rash"*)
- Maps to the appropriate specialist (cardiologist, neurologist, dermatologist, etc.)
- 20+ symptom categories supported — runs fully in the browser, no external API needed

Quick-tag chips are provided for common symptoms for a faster experience.

---

## 🎨 UI Design System

MediCore uses a modern **Soft UI / Glassmorphism** design aesthetic:

| Token | Value | Purpose |
|---|---|---|
| `--primary` | `hsl(221, 83%, 53%)` | Primary blue |
| `--bg-main` | `hsl(210, 40%, 96%)` | Page background |
| `--bg-card` | `hsl(0, 0%, 100%)` | Card surfaces |
| `--text-main` | `hsl(222, 47%, 11%)` | Body text |
| `--text-muted` | `hsl(215, 16%, 47%)` | Secondary text |
| `--border` | `hsl(214, 32%, 91%)` | Borders |
| `--success` | `hsl(142, 70%, 45%)` | Success state |
| `--danger` | `hsl(0, 84%, 60%)` | Danger/error state |
| `--warning` | `hsl(38, 92%, 50%)` | Warning state |

**Typography:** `Outfit` (headings) + `Inter` (body) from Google Fonts  
**Icons:** [Phosphor Icons](https://phosphoricons.com/) — lightweight, consistent, professional  
**Effects:** `backdrop-filter: blur()` glassmorphism on sidebar/navbar, smooth hover transitions

---

## 📊 Dashboard Features

- **Patient**: Health vitals (mock), upcoming appointments table, weekly activity chart, AI symptom checker with quick-tag chips
- **Doctor**: Today's patients schedule, total patient count, appointment completion rate, patient rating, weekly bar chart
- **Receptionist**: System-wide appointment table with filter tabs (All/Booked/Cancelled), doughnut status chart, daily trend chart
- **All Roles**: Profile management (name/email update), password change, notification preferences with toggle switches

---

## 🔒 Security

- Passwords hashed with `werkzeug.security` (PBKDF2-HMAC-SHA256)
- All dashboard routes protected with `@login_required`
- Role enforcement on every sensitive endpoint (returns 403 on violation)
- `SECRET_KEY` and `MONGO_URI` loaded strictly from environment (never hardcoded)
- `.env` excluded from version control via `.gitignore`