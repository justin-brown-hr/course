# Step 4 — Email Capture Funnel

**Goal:** Visitor opts in at `/bonus-template` → receives lead magnet PDF → tagged for future emails.

*(Matches call: “another little template that people can get by signing up for email”)*

---

## Part A — Prepare lead magnet

1. Get client's bonus template PDF (or create placeholder)
2. Upload to **Media storage**
3. Note direct download link (or attach in email)

---

## Part B — Create opt-in funnel

1. **Funnels** → **Create**
2. Goal: **Build an audience**
3. Name: `Book Buyer Lead Magnet`
4. Domain: `www.sovenroc.com`

### Step 1 — Opt-in page (`/bonus-template`)

1. Add step → **Opt-in page**
2. URL path: `bonus-template`
3. Edit page — copy from [`content/pages/lead-magnet-optin.md`](content/pages/lead-magnet-optin.md)
4. Form fields: **Email** (required), **First name** (optional)

### Step 2 — Thank you page (`/thank-you`)

1. Add step → **Thank you page**
2. URL path: `thank-you`
3. Copy from [`content/pages/thank-you.md`](content/pages/thank-you.md)
4. Include link to free course: `/free-course`

---

## Part C — Email delivery

### Option A — Automation on funnel (recommended)

1. Select **Opt-in page** step
2. **Automation rules** → **Funnel step form subscribed**
3. Actions:
   - **Send email** → Welcome + lead magnet (see [`content/emails/01-lead-magnet-delivery.md`](content/emails/01-lead-magnet-delivery.md))
   - **Add tag** → `book-lead-magnet`
   - Optional: **Subscribe to campaign**

### Option B — Campaign email

1. **Emails** → **Campaigns** → **Create**
2. Paste email from `content/emails/01-lead-magnet-delivery.md`
3. Attach or link lead magnet PDF
4. Trigger via automation rule above

---

## Part D — Welcome sequence (optional, recommended)

Create 2–3 follow-up emails in **Campaigns**:

| # | File | Send after |
|---|------|------------|
| 1 | `01-lead-magnet-delivery.md` | Immediately |
| 2 | `02-welcome-day-1.md` | 1 day |
| 3 | `03-course-invite-day-3.md` | 3 days |

Connect in **Automation** → workflow or campaign schedule.

---

## Part E — Test email flow

1. Use a fresh test email address
2. Submit opt-in form
3. Confirm:
   - [ ] Redirect to thank-you page
   - [ ] Delivery email received (check spam)
   - [ ] Tag applied in Contacts
   - [ ] PDF/link works on mobile

**Screenshot for client:** Funnel map + test email inbox.
