## Solve Sri Lanka – Project Plan and Implementation Tracker

### 1) Document Control
| Version | Date        | Author        | Status | Reviewer   |
|--------:|-------------|---------------|--------|------------|
| 1.0     | 09-Aug-2025 | SolveSL Team  | Draft  | TBC |

---

### 2) Purpose and Scope (from PRD)
- Build a national crowdsourcing and open innovation platform for challenges and solutions.
- In-scope: Web app, challenge submission, solution collaboration, analytics, gamification, multilingual, role-based access, secure auth.
- Out-of-scope (Phase-0): Offline events, payments.

---

### 3) Delivery Milestones (Timeline)
- MVP (Month 1–3): Auth (email + social), challenge submission, admin moderation, basic profiles, public voting, multilingual UI.
- Advanced (Month 4–6): Collaboration (messaging/forums), gamification, analytics dashboards, institution profiles.
- Enhanced (Month 7–9): AI recommendations, impact reporting, external API integrations.

---

### 4) Architecture and Tech Choices
- Stack: Django 5, Django Templates (server-rendered), optional DRF for APIs, PostgreSQL/MySQL (start with SQLite for dev), Redis (Celery tasks), S3-compatible storage for media.
- Apps layout:
  - `accounts` (auth, social login, 2FA, RBAC)
  - `profiles` (user/institution profiles, badges)
  - `challenges` (submission, moderation, categories/tags, media)
  - `solutions` (development threads, voting, comments)
  - `projects` (converted challenges, milestones, stakeholders)
  - `collab` (messaging, forums)
  - `analytics` (dashboards, metrics)
  - `gamification` (points, badges, leaderboards)
  - `pages` (static content: About, Contact, etc.)
- Key dependencies (to be added):
  - Auth/Social: `django-allauth`
  - 2FA: `django-otp` (+ `django-two-factor-auth`)
  - API: `djangorestframework` (add for open APIs)
  - Media: `django-storages[boto3]` (prod)
  - Tasks: `celery`, `redis`
  - Security: `django-axes` (rate-limiting), `whitenoise` (static)
  - i18n: built-in Django i18n + `gettext` catalogs (en, si, ta)
  - Lint/Test: `ruff`, `black`, `pytest-django`, `coverage`
- Environments:
  - Dev: SQLite, DEBUG on
  - Staging/Prod: Postgres/MySQL, DEBUG off, S3 media, Celery, HTTPS

---

### 5) Role-Based Access Control (RBAC)
| Role              | Permissions (high level) |
|-------------------|--------------------------|
| Admin             | Full: user/content mgmt, moderation, analytics, settings |
| Public User       | View, submit challenges, vote, comment |
| Researcher        | Submit solutions, collaborate, comment |
| Institution       | Manage assigned projects, milestones, stakeholders |
| Solution Provider | Implement and update project status |

Tasks:
- [ ] Define roles and groups in `accounts` (Django `Group` + `Permission`)
- [ ] Decorators/permissions for views and APIs
- [ ] Admin UI for role assignment

---

### 6) Data Model (initial draft)
- `accounts.User` (extend AbstractUser or OneToOne Profile):
  - fields: username/email, is_verified, two_factor_enabled
- `profiles.Profile`:
  - user FK, name, location, expertise, portfolio URL, achievements
- `profiles.Institution`:
  - org name, type, description, past projects, expertise areas
- `challenges.Challenge`:
  - title, description, category, tags, attachments (images/video), is_anonymous, status: Draft/Pending/Approved/Rejected, created_by
- `solutions.Solution`:
  - challenge FK, author FK, body, attachments, votes, status, collaborators M2M
- `projects.Project`:
  - source_challenge FK, status: Proposed/In Progress/Completed, stakeholders, assigned_to (Institution or Provider)
- `projects.Milestone`:
  - project FK, title, due_date, status, update_log
- `collab.Message` / `collab.Thread`
- `collab.Forum`, `collab.Topic`, `collab.Post`
- `gamification.Badge`, `gamification.Award`, `gamification.LeaderboardEntry`
- `analytics.Event` (page views, votes, submissions), `analytics.MetricSnapshot`

Tasks:
- [ ] Finalize model fields and constraints
- [ ] Create migrations
- [ ] Register models in admin

---

### 7) Feature Breakdown with Acceptance Criteria

#### 7.1 User Management & Access Control (MVP)
- [ ] Email registration/login/logout/password reset (Django + allauth)
- [ ] Social login (Google, Facebook, LinkedIn)
- [ ] 2FA via TOTP (django-otp)
- [ ] Anonymous challenge submission flag and reviewer-only visibility of author
- [ ] RBAC enforced on all protected views
Acceptance:
- Can log in via email and at least one social provider; 2FA optional toggle; unauthorized users blocked from restricted pages.

#### 7.2 User Profiles (MVP/Advanced)
- [ ] Individual profile: name, location, expertise, solved challenges, achievements
- [ ] Institution profile: org details, projects, expertise
- [ ] Badges system with award rules
Acceptance:
- Profiles visible publicly; users can edit own profile; badges show on profile.

#### 7.3 Challenge Submission & Moderation (MVP)
- [ ] Basic and detailed forms with media uploads (size limits, auto-trim/thumbnail)
- [ ] Categorization & tagging with filterable views
- [ ] Moderation workflow: Pending -> Approved/Rejected
Acceptance:
- Submissions persist; admin can approve; approved appear in listings; media stored and rendered.

#### 7.4 Solution Development & Engagement (MVP/Advanced)
- [ ] Submit solutions to challenges
- [ ] Public voting/upvoting and comments
- [ ] Collaborative workspaces (co-authors, revision notes) — Advanced
Acceptance:
- Solutions list under each challenge; voting up/down tallies; comments threaded.

#### 7.5 Project Tracking (MVP/Advanced)
- [ ] Convert accepted challenge to project
- [ ] Milestones with status updates
- [ ] Assign stakeholders and responsible parties
Acceptance:
- Milestones tracked with statuses; project overview aggregates progress.

#### 7.6 Analytics & Reporting (Advanced)
- [ ] Dashboard: challenges count, active/completed projects, engagement stats
- [ ] Impact assessment forms and reporting
- [ ] Feedback capture at stages
Acceptance:
- Dashboard cards and charts render from stored analytics; CSV export.

#### 7.7 Collaboration Tools (Advanced)
- [ ] Secure messaging (per-thread, participant ACLs)
- [ ] Public/private forums per topic
Acceptance:
- Users can message with consent; moderators can manage forums.

#### 7.8 Incentives & Gamification (Advanced)
- [ ] Points for actions; badges; leaderboards
- [ ] Certificates export (PDF)
Acceptance:
- Leaderboard updates periodically; badges awarded by rules.

#### 7.9 Security, Privacy, Accessibility, Localization (Cross-cutting)
- [ ] GDPR/local compliance; privacy controls; regular security scans
- [ ] WCAG AA: semantic HTML, keyboard nav, ARIA, high-contrast theme, captions
- [ ] i18n: English, Sinhala, Tamil; language switcher; locale files
Acceptance:
- Axe/lighthouse accessibility checks pass; translations present; security headers set.

#### 7.10 Integrations and Open APIs (Enhanced)
- [ ] Open APIs for challenges/solutions/projects (read endpoints)
- [ ] WhatsApp and LinkedIn share/integration
- [ ] Government database hooks (placeholder adapters)
Acceptance:
- API endpoints documented; integrations behind feature flags and audit logs.

---

### 8) Project Execution Plan (by Milestone)

#### MVP (M1–M3)
- Foundations
  - [x] Create apps: `accounts`, `profiles`, `challenges`, `solutions`, `projects`, `pages`
  - [ ] Install/configure: allauth, 2FA, whitenoise, ruff/black, pytest
  - [ ] Base navigation and multilingual UI shell
- Core Features
  - [ ] Email/social auth, 2FA
  - [x] Challenge forms (basic) + moderation workflow scaffold
  - [x] Solutions with voting (basic)
  - [x] Profiles (basic model/admin)
  - [ ] Convert to project + milestones
- Non-Functional
  - [ ] Security headers, CSRF/CSP, cookie security
  - [ ] i18n scaffolding (en, si, ta) + language switcher
  - [ ] Basic analytics events
- Deliverables
  - [ ] Admin ready; smoke tests; README; `.env.example`

#### Advanced (M4–M6)
- [ ] Messaging + forums
- [ ] Gamification
- [ ] Analytics dashboards
- [ ] Institution profiles
- [ ] Performance tuning and caching

#### Enhanced (M7–M9)
- [ ] AI recommenders (challenge-solution matching)
- [ ] Impact reporting framework
- [ ] External APIs and integrations (feature-flagged)

---

### 9) Work Breakdown and Tracking

#### 9.1 Backlog Board
| ID | Task | Epic | Status | Owner | Due |
|----|------|------|--------|-------|-----|
| A1 | Configure `django-allauth` | Auth | Todo |  |  |
| A2 | Enable 2FA with `django-otp` | Auth | Todo |  |  |
| A3 | RBAC groups/permissions | Auth | Todo |  |  |
| C1 | Challenge models/migrations | Challenges | In progress |  |  |
| C2 | Challenge forms + media | Challenges | Todo |  |  |
| C3 | Moderation queue/UI | Challenges | In progress |  |  |
| S1 | Solution models + voting | Solutions | In progress |  |  |
| S2 | Comments (threaded) | Solutions | Todo |  |  |
| P1 | Project conversion flow | Projects | Todo |  |  |
| P2 | Milestones UI | Projects | In progress |  |  |
| PR1 | Profiles (user) | Profiles | In progress |  |  |
| PR2 | Institution profiles | Profiles | Todo |  |  |
| G1 | Points/badges | Gamification | Todo |  |  |
| AN1 | Events + dashboard | Analytics | Todo |  |  |
| CO1 | Messaging | Collab | Todo |  |  |
| FO1 | Forums | Collab | Todo |  |  |
| NF1 | i18n (en/si/ta) | NFR | Todo |  |  |
| NF2 | Accessibility AA | NFR | Todo |  |  |
| SEC1| Security headers/CSP | NFR | Todo |  |  |
| DEV1| CI/CD pipeline | DevOps | Todo |  |  |
| DEV2| Dockerfile + compose | DevOps | Todo |  |  |

#### 9.2 Definition of Done (per feature)
- Tests ≥ 80% coverage; CI green
- i18n strings extracted and translated
- Accessibility checks pass (axe/lighthouse)
- Security scan (Bandit/Trivy container) clean
- Documentation updated

---

### 10) Environment & DevOps

#### 10.1 Environments
- Local: `sqlite`, `DEBUG=True`
- Staging/Prod: `Postgres/MySQL`, `DEBUG=False`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, HTTPS, `whitenoise`, S3

#### 10.2 CI/CD
- GitHub Actions:
  - Lint (ruff/black), tests (pytest), coverage
  - Build Docker image
  - Deploy to staging on main; manual prod promotion

#### 10.3 Config
- `.env.example`
```
DEBUG=True
SECRET_KEY=change-me
ALLOWED_HOSTS=localhost,127.0.0.1
# DATABASE_URL=postgres://user:pass@localhost:5432/solvesl
# CSRF_TRUSTED_ORIGINS=http://localhost:8000
# EMAIL_BACKEND=console
```

---

### 11) Security, Privacy, Accessibility

#### Security/Privacy
- [ ] HTTPS, HSTS, secure cookies, CSRF
- [ ] 2FA, rate limiting (`django-axes`)
- [ ] PII minimization; privacy controls for visibility
- [ ] Audit trails for moderation and changes
- [ ] Periodic security audits (SLCERT-ready)

#### Accessibility
- [ ] WCAG 2.1 AA
- [ ] Keyboard navigation, ARIA roles, semantic HTML
- [ ] High-contrast theme toggle
- [ ] Captions/subtitles for media

---

### 12) Localization (en, si, ta)
- [ ] Enable i18n and `LocaleMiddleware`
- [ ] Extract `.po` files; translation workflow
- [ ] Language switcher in navbar
- [ ] Regional categorization for challenges

---

### 13) Analytics & Monitoring
- [ ] Event logging (submissions, votes, comments)
- [ ] Dashboard with KPIs: challenges, active/completed projects, user engagement
- [ ] Uptime/response/load metrics; alerts
- [ ] Periodic audits and reports

---

### 14) Risks & Mitigation
| Risk | Mitigation |
|------|------------|
| Low public engagement | Marketing, social integrations, gamification rewards |
| Data privacy breaches | Encryption in transit/at rest, audits, least-privilege |
| Technical downtime | Scalable infra, health checks, backups, monitoring |
| Language challenges | Professional translation + community review |

---

### 15) Success Metrics (KPI Targets)
- Monthly active users
- Challenges submitted and solved
- Average solution development time
- Impact score of implemented projects

---

### 16) Implementation Checklist (Quick)
- [ ] Apps scaffolded (`accounts`, `profiles`, `challenges`, `solutions`, `projects`, `pages`)
- [ ] Auth (email + at least one social), 2FA
- [ ] Challenges with moderation and media
- [ ] Solutions with voting and comments
- [ ] Projects with milestones
- [ ] Profiles (user); Institutions (advanced)
- [ ] i18n (en/si/ta)
- [ ] Accessibility AA
- [ ] CI/CD + tests + coverage
- [ ] Analytics dashboard
- [ ] Gamification (advanced)

---

### 17) ADR Log (Decisions)
| Date | Decision | Context | Status |
|------|----------|---------|--------|
|      | Django monolith with modular apps | Speed to MVP, team skillset | Proposed |
|      | Use Django Templates (SSR) | Faster dev, SEO-friendly, simpler hosting | Proposed |
|      | Add DRF only for open APIs | Keeps MVP lean | Proposed |
|      | Postgres in prod | Reliability, indexing, FTS | Proposed |
|      | Celery + Redis | Background jobs (emails, metrics) | Proposed |

---

### 18) Quick Start (Dev)
- `pip install -r requirements.txt`
- `python manage.py migrate`
- `python manage.py createsuperuser`
- `python manage.py runserver`

Placeholders to replace:
- Author/Reviewer in Document Control
- Owners/Due dates in Backlog Board


#### .env.example
```
DEBUG=True
SECRET_KEY=dev-secret-key-change-me
ALLOWED_HOSTS=localhost,127.0.0.1
# DATABASE_URL=sqlite:///C:/Users/USER/Desktop/SolveSL/db.sqlite3
# For MySQL/MariaDB (if used):
# DATABASE_URL=mysql://user:password@localhost:3306/solvesl
```


