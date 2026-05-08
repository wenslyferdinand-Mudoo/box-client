# plan.md — Box Client (SaaS CRM + Subscriptions)

## Objectives
- Deliver a production-ready **React (PWA-ready) + FastAPI + MongoDB** CRM/subscription platform with **clean API separation** to enable future Flutter migration.
- V1 focuses on: **Auth**, **Dashboard**, **Clients**, **Tags**, **Subscriptions**, **Services** (dark-mode only, French UI).
- Prepare multi-tenant SaaS: enforce `business_id` on every entity (V1 = 1 business/account).
- Ensure secure auth: **JWT + refresh tokens + bcrypt + Google OAuth**.

## Implementation Steps (Phased)

### Phase 1 — Foundation (Backend + Frontend baseline)
**Scope:** app skeleton, DB, auth foundations, dark UI shell.

**User stories (Phase 1)**
1. As a user, I can create an account with email/password so I can access my workspace.
2. As a user, I can log in and stay logged in via refresh token so I don’t re-authenticate frequently.
3. As a user, I can sign in with Google so onboarding is faster.
4. As a user, I see a dark-mode-only interface that works on mobile and desktop.
5. As a user, I’m redirected away from protected pages when not authenticated.

**Backend (FastAPI + MongoDB)**
- Create repo structure: `backend/app/{core,api,models,schemas,services,db,utils}` with versioned API: `/api/v1`.
- MongoDB setup (Motor/Beanie or PyMongo + Pydantic); base fields: `business_id`, `created_at`, `updated_at`.
- Collections (minimum for Phase 1): `users`, `businesses`, `refresh_tokens`.
- Auth:
  - Email/password register/login (bcrypt hashing).
  - JWT access tokens + refresh tokens (rotation + revoke list/collection).
  - Roles/claims scaffold: `user_id`, `business_id`.
  - Google OAuth integration (Emergent-managed): create endpoints/callback wiring + user provisioning rules.
- Security hardening basics: CORS, rate-limit scaffold, input validation, consistent error model.
- Docker-ready backend: `Dockerfile`, `docker-compose` (api + mongo), env config.

**Frontend (React, responsive, PWA-ready)**
- Repo structure: `frontend/src/{app,features,components,lib,services,styles}`.
- Routing (React Router) with protected routes and auth state (access/refresh flow).
- Dark theme system only (tokens, typography Inter/SF Pro fallback), responsive layout.
- Pages: Login, Register, Forgot Password (UI + API wiring; password reset token flow can be stubbed as endpoint placeholders if email is not configured).
- API client layer (typed fetch/axios wrapper): base URL, token attach, refresh-on-401.
- PWA groundwork: manifest, icons placeholders, service worker config (no offline guarantees yet).

**Phase 1 validation (must pass before Phase 2)**
- End-to-end: register → login → refresh → logout → protected route behavior.
- Google OAuth: complete auth flow in deployed env (redirect URI correct) and creates/links user.

---

### Phase 2 — V1 Core CRM (Dashboard + Clients + Tags + Subscriptions + Services)
**Scope:** production CRUD + core dashboard metrics; keep architecture modular.

**User stories (Phase 2)**
1. As a user, I can create/edit/archive a client with photo, contacts and notes.
2. As a user, I can tag/classify clients (VIP, Toxic, etc.) with color/icon/priority to segment my CRM.
3. As a user, I can create a subscription for a client with category, price, dates, and renewal status.
4. As a user, I see a dashboard with total clients, active/inactive, MRR-like revenue and monthly trend.
5. As a user, I can create services delivered to a client and see basic service totals.

**Backend**
- Add collections + indexes: `clients`, `tags`, `categories`, `subscriptions`, `services`, `transactions` (minimal V1 fields).
- Enforce `business_id` filtering in a single place (dependency/middleware pattern).
- CRUD endpoints (REST) with pagination, search, sort:
  - Clients: photo URL storage strategy (prepare for S3 later; V1 can store uploaded file locally or store external URL).
  - Tags: name/color/icon/priority.
  - Categories: for subscriptions.
  - Subscriptions: start/end, price (USD), status, renewal date.
  - Services: per client, price/cost optional.
- Dashboard aggregation endpoints (Mongo aggregations): monthly revenue, counts, renewal rate scaffold.
- Alert-ready data model: compute `expires_soon` (2-day rule) via query filters.

**Frontend**
- App shell after login: sidebar/bottom-nav responsive (mobile-first).
- Core screens:
  - Dashboard with cards + charts.
  - Clients list/detail/edit; tag assignment; activity status.
  - Tags manager.
  - Subscriptions list/detail; category selector; renewal indicators.
  - Services list/create per client.
- Component library: reusable cards, tables/lists, modals, forms, toasts.
- French UI strings via i18n scaffold (single locale now, structure ready).

**Phase 2 testing**
- Run 1 full E2E pass: create client → tag → create subscription/service → verify dashboard updates.
- Verify all queries are correctly scoped by `business_id`.

---

### Phase 3 — Expansion (PDF Reports + Notifications + Settings + Advanced Analytics)
**User stories (Phase 3)**
1. As a user, I can export a monthly report (PDF/CSV) with my business branding.
2. As a user, I receive notifications for subscriptions expiring in 2 days.
3. As a user, I can manage business profile, logo, currency (default USD) and tax settings.
4. As a user, I can view advanced analytics (retention, renewal rate, top clients) with interactive charts.
5. As a user, I can view a notifications center and mark items as read.

**Implementation**
- PDF/report service layer (HTML-to-PDF or report generator), stored in `reports`.
- Notifications pipeline: scheduled job mechanism (prepare; pick approach based on deployment: cron/worker).
- Settings module: `businesses` updates + security settings scaffold.
- Analytics module: dedicated endpoints + materialized aggregation strategy (store snapshots in `analytics`).

---

### Phase 4 — Polish & Production Hardening
**User stories (Phase 4)**
1. As a user, the app feels fast with smooth transitions and no jank on mobile.
2. As a user, I can use the app as a PWA with install prompt and stable routing.
3. As an admin, I can audit key events (logins, exports, deletions).
4. As a user, I can switch language later without breaking UI layout (i18n ready).
5. As a business owner, I trust data safety via export/backup primitives.

**Implementation**
- Performance: query optimization, indexes, frontend code-splitting.
- UI polish: micro-interactions, skeleton loading, empty/error states.
- Observability: structured logs, error tracking hooks.
- Security: tighter token policies, rate limits, permission checks.

## Next Actions
1. Create monorepo structure: `/backend` and `/frontend` with Docker + env templates.
2. Implement Phase 1 backend auth (JWT+refresh+bcrypt) + Mongo connection + user/business collections.
3. Implement Phase 1 frontend auth flows (login/register/forgot) + protected routes + dark theme.
4. Configure and verify Google OAuth end-to-end in target environment.
5. Run Phase 1 validation checklist; pause for confirmation before Phase 2.

## Success Criteria
- Phase 1: All auth flows work end-to-end (email/password + refresh + logout + Google OAuth) and UI is responsive dark-only with protected routing.
- Phase 2: Stable CRUD for clients/tags/subscriptions/services; dashboard aggregates are accurate; strict `business_id` scoping.
- Phase 3: Reports export, notifications, settings, and advanced analytics available and consistent.
- Phase 4: PWA-ready polish, performance, observability, and security hardening complete.
