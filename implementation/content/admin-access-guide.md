# Admin Access Guide — Add & Remove Users Safely

## Roles in systeme.io

| Role | Can do | Cannot access |
|------|--------|---------------|
| **Owner** | Everything including billing, domains, payment gateway | — |
| **Admin** | Courses, funnels, emails, contacts, API, webhooks, invite assistants | Payment gateway, custom domains, owner plan/billing |
| **Assistant** | Edit content, courses, funnels, emails, view contacts | Payment gateway, custom domains, advanced billing |

**Recommendation for second admin:** Use **Assistant** for day-to-day content updates.

---

## Add a new team member

1. Log in as **account owner**
2. Profile → **Settings** → **Workspace members**
3. Click **Invite**
4. Enter email address
5. Click **Invite**
6. User accepts email invitation
7. Optional: three dots → **Edit role** → Assistant or Admin

---

## Remove a team member

1. **Settings** → **Workspace members**
2. Find the user → three dots → **Remove**
3. Confirm — access ends immediately

---

## Change someone's role

1. Workspace members → three dots → **Edit role**
2. Select new role → **Save**

---

## Security tips

- Never share the owner password
- Use unique emails for each team member
- Enable two-factor authentication on systeme.io and Namecheap
- Remove contractors after project completion if no longer needed
- Review workspace members quarterly

---

## What assistants should never see

By platform design, assistants cannot access:

- Stripe/PayPal credentials
- Custom domain DNS settings
- Owner subscription/billing
- Owner personal profile settings

If someone needs payment or domain access, only the **account owner** should perform those tasks.
