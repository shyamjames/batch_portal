# Student Skill Portal — Build Spec

## Overview
Web app for a college batch. Students create a "card" listing skills + value they provide. Recruiters browse publicly (no login), search/filter by skill, view matching students in a card grid.

## Stack
- Backend: Django 5.x + PostgreSQL
- Frontend: Django templates + Tailwind CSS + HTMX (for live search/filter, no full page reload)
- Auth: Django built-in auth (email + password)
- No REST API needed — server-rendered HTML

## User roles
1. **Student** — must log in to create/edit own card. Cannot view/edit others' cards.
2. **Recruiter / public visitor** — no login. Can only view + search. No write access anywhere.

## Data models

### Student
- `user` (OneToOne → Django User, or custom fields: email, password via auth)
- `name` (CharField)
- `batch` (CharField, e.g. "MCA 2026-27")
- `bio` (TextField, optional)
- `photo` (ImageField, optional)
- `github_link` (URLField, optional)
- `linkedin_link` (URLField, optional)
- `created_at`, `updated_at`

### Skill
- `name` (CharField, unique) — e.g. "Java", "DevOps", "React"

### StudentSkill (through table, M2M)
- `student` (FK → Student)
- `skill` (FK → Skill)
- `proficiency` (CharField, choices: beginner/intermediate/expert — optional, can skip for v1)

### Certification
- `student` (FK → Student)
- `name` (CharField) — certification title
- `issuer` (CharField) — issuer or platform name
- `link` (URLField) — verification URL, credential page, or public certificate link
- `skills` (ManyToMany → Skill) — skills demonstrated or covered by the certification
- `created_at`, `updated_at`

## Pages / Views

### 1. Homepage `/` (public, no login)
- Card grid of all students (Student name, photo, batch, top skills as tags)
- Search bar (keyword — matches name/bio/skill name via `icontains` or Postgres full-text search)
- Tag filter chips (checkbox list of Skill objects, AND/OR toggle optional for v1 — default OR)
- Use HTMX: search/filter triggers partial reload of grid only (no full page refresh)
- Click card → student detail page

### 2. Student detail `/student/<id>/` (public)
- Full profile: photo, bio, skill list with proficiency, github/linkedin links, certifications with provider and link

### 3. Signup `/signup/`
- Email + password, creates Student profile on registration

### 4. Login `/login/`, Logout `/logout/`
- Standard Django auth views

### 5. Dashboard `/dashboard/` (login required)
- Edit own profile: name, bio, photo, github/linkedin
- Add/remove skills (multi-select or tag input, autocomplete against existing Skill table, allow creating new skill if not found)
- Add/remove any number of certifications, each with name, provided by, link, and related skills
- Save via form POST, redirect back to dashboard with success message

## Search/filter logic (homepage)
- Keyword param `q`: filter `Student.objects.filter(Q(name__icontains=q) | Q(bio__icontains=q) | Q(skills__name__icontains=q)).distinct()`
- Tag param `skills` (multi-value): filter `Student.objects.filter(skills__id__in=selected_skill_ids).distinct()`
- Combine both filters together (AND between keyword result and tag result)
- Return partial template (grid only) for HTMX requests, full page otherwise

## Templates
- `base.html` — nav (logo, login/signup or dashboard/logout depending on auth state)
- `home.html` — search bar + filter chips + card grid (extends base)
- `_card_grid.html` — partial, just the grid (for HTMX swap)
- `student_detail.html`
- `dashboard.html` — edit form
- `signup.html`, `login.html`

## Non-functional
- Mobile responsive (Tailwind grid, `auto-fit minmax`)
- No admin-only bulk edit needed for v1 (manual per-student edit only, per requirement)
- Deploy target undecided — keep settings.py env-var driven (`DATABASE_URL`, `SECRET_KEY`, `DEBUG`) so it deploys anywhere (EC2, Railway, Render)

## Out of scope for v1
- Recruiter accounts/login
- Resume upload/parsing
- Email notifications
- Admin bulk import (manual entry only, per spec)

## Suggested build order
1. Django project + Student/Skill/StudentSkill/Certification models + migrations
2. Auth: signup/login/logout + Student profile auto-create on signup
3. Dashboard: edit form for own profile + skill add/remove
4. Homepage: card grid, static first (no search)
5. Add HTMX search + tag filter
6. Student detail page
7. Polish: Tailwind styling, empty states, mobile check
