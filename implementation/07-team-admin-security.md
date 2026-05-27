# Step 7 — Team Admin & Security

**Goal:** Second admin can manage content; sensitive billing/domain settings stay with account owner.

---

## Part A — Invite second admin

1. **Settings** → **Workspace members**
2. Click **Invite**
3. Enter second admin email from `config/project-config.yaml`
4. They accept invite via email

### Role recommendation

| Role | Use when |
|------|----------|
| **Assistant** | Can edit funnels, courses, emails, contacts — **cannot** access payment gateway, custom domains, or owner's plan/billing |
| **Admin** | Broader settings (API, webhooks, tax settings) — still **no** payment gateway or custom domains |

**For this project:** Use **Assistant** unless client needs API/webhook access.

To set role: three dots next to member → **Edit role** → Assistant → Save

---

## Part B — What stays owner-only (by design)

These sections are **never** visible to assistants/admins:

- Profile / account owner personal settings
- **My plan** (subscription billing)
- **Payment gateway** (Stripe/PayPal credentials)
- **Custom domains**
- Affiliate program (owner)
- Manage subscriptions

Document this for client so they know why the second admin can't see billing.

---

## Part C — Add/remove access safely

### To add a user

1. Workspace members → Invite → choose role → Send
2. User accepts email invite

### To remove a user

1. Workspace members → three dots → **Remove**
2. Confirm removal — access revoked immediately

### Security best practices (share with client)

- [ ] Owner enables 2FA on systeme.io and Namecheap
- [ ] Unique passwords per platform
- [ ] Remove freelancer access after project if no longer needed (or keep as assistant per agreement)
- [ ] Never share owner login — use workspace invites only

Full SOP: [`content/admin-access-guide.md`](../content/admin-access-guide.md)

**Screenshot for client:** Workspace members list with roles visible.
