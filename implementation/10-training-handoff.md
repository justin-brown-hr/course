# Step 10 — Training & Handoff

Record **short screen-share videos** (5–10 min each) covering the topics below. Use scripts in [`content/training/`](../content/training/).

---

## Required tutorial videos

| # | Title | Script | Est. length |
|---|-------|--------|-------------|
| 1 | How to update homepage text & images | `01-manage-pages.md` | 8 min |
| 2 | How to add videos & downloads to course | `02-manage-course.md` | 10 min |
| 3 | How to edit emails & automations | `03-manage-emails.md` | 8 min |
| 4 | How to add a new paid product | `04-add-paid-product.md` | 8 min |
| 5 | How to manage users & exports | `05-admin-and-backup.md` | 6 min |

Upload recordings to client-owned storage (Google Drive link in handoff message).

---

## Live handoff call agenda (30–45 min)

1. Walk through QR scan → course enrollment (5 min)
2. Walk through email opt-in → delivery (5 min)
3. Show where to edit each page (5 min)
4. Show course module/lecture editor (5 min)
5. Show contacts, tags, export (5 min)
6. Q&A (10 min)

---

## Handoff package checklist

Deliver to client on Freelancer:

- [ ] Live site URL
- [ ] QR code PNG + print spec
- [ ] This repo / PDF export of all docs
- [ ] Tutorial video links
- [ ] Completed [`test-report.md`](test-report.md)
- [ ] [`content/management-cheat-sheet.md`](../content/management-cheat-sheet.md)
- [ ] Filled [`../config/project-config.yaml`](../config/project-config.yaml)
- [ ] Daily screenshots archive (Days 1–5)

---

## Updating QR if URL changes

If course URL path changes:

1. Update funnel/course URL in systeme.io
2. Re-run: `python scripts/generate_qr.py --url "NEW_URL" --output assets/qr/book-course-qr.png`
3. Client reprints book QR or issues errata sticker for existing books

---

## Post-project access

Per agreement, either:

- **Keep** freelancer as assistant for support retainer, or
- **Remove** freelancer from Workspace members after acceptance

Document which option client chose: _______________
