# Implementation Guide — systeme.io + Namecheap

Use this folder to **execute** the client project. Work in order; check off items in [`progress-tracker.md`](progress-tracker.md) and send **daily screenshots** to the client.

## Before you start

1. Fill in [`../config/project-config.yaml`](../config/project-config.yaml) with the real domain, emails, and course names.
2. Confirm you have **systeme.io workspace access** (assistant or admin invite accepted).
3. Confirm you have **Namecheap** access (Advanced DNS tab).
4. Collect client assets: logo, images, PDF templates, videos (or use placeholders).

## Implementation order

| Step | Doc | Time est. |
|------|-----|-----------|
| 1 | [01-domain-dns.md](01-domain-dns.md) | 30–60 min (+ up to 48h DNS propagation) |
| 2 | [02-site-and-branding.md](02-site-and-branding.md) | 2–3 hours |
| 3 | [03-free-course.md](03-free-course.md) | 2–4 hours |
| 4 | [04-email-funnel.md](04-email-funnel.md) | 2–3 hours |
| 5 | [05-analytics-payments.md](05-analytics-payments.md) | 1–2 hours |
| 6 | [06-legal-pages.md](06-legal-pages.md) | 1–2 hours |
| 7 | [07-team-admin-security.md](07-team-admin-security.md) | 30 min |
| 8 | [08-backup-export.md](08-backup-export.md) | 30 min |
| 9 | [09-testing.md](09-testing.md) | 2–3 hours |
| 10 | [10-training-handoff.md](10-training-handoff.md) | 2–3 hours |

## Content & assets (copy-paste ready)

- Page copy: [`content/pages/`](content/pages/)
- Email sequences: [`content/emails/`](content/emails/)
- Legal templates: [`content/legal/`](content/legal/)
- Course outline: [`content/course-outline.md`](content/course-outline.md)

## QR code

After the free course URL is live:

```bash
pip3 install qrcode[pil]
python3 scripts/generate_qr.py --url "https://www.sovenroc.com/free-course" --output assets/qr/book-course-qr.png
```

Deliver `assets/qr/book-course-qr.png` + print spec in [`content/qr-spec.md`](content/qr-spec.md).

## 5-day plan (matches requirements)

| Day | Focus |
|-----|-------|
| **Day 1** | Steps 1–2 + legal drafts |
| **Day 2** | Step 3 + QR code |
| **Day 3** | Steps 4–5 |
| **Day 4** | Steps 6–8 + client asset upload |
| **Day 5** | Steps 9–10 + final screenshots |

**No work on Sundays.**

## What I cannot do from this repo

systeme.io and Namecheap are configured in their web dashboards. This repo gives you **exact steps, copy, and checklists**. You perform clicks in:

- https://systeme.io/dashboard
- https://ap.www.namecheap.com/domains/list/

If DNS values differ from examples, **always use the CNAME values shown in your systeme.io Custom Domains popup** (they are unique per account).
