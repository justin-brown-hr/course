# Backup & Export — Standard Operating Procedure

**Owner:** [Client name]  
**Review:** Every 90 days or before major site changes

---

## 1. Export contacts (monthly)

1. Log in to systeme.io
2. Go to **Contacts**
3. Click **Export** (or select contacts → Export)
4. Save CSV to client cloud folder: `[Client Drive]/Backups/contacts-YYYY-MM-DD.csv`

**Includes:** Names, emails, tags, subscription dates

---

## 2. Backup media files (after each upload)

1. Go to **Media storage**
2. Download new videos, PDFs, images to local/cloud folder
3. Folder structure:

```
Backups/
  media/
    course-videos/
    templates/
    images/
  contacts/
  emails/          ← copy of email text from campaigns
```

---

## 3. Document funnel & automation changes

Before editing a live funnel:

1. **Duplicate** the funnel (Funnels → ⋮ → Duplicate)
2. Name: `[Funnel name] - backup YYYY-MM-DD`
3. Screenshot automation rules after changes

---

## 4. Course structure backup

Export is manual — maintain a living doc (this repo's `course-outline.md`):

- Module names
- Lecture titles
- File names for each download
- Video filenames

Update whenever you add/remove lectures.

---

## 5. DNS & domain

Account owner should save:

- Screenshot of Namecheap Advanced DNS
- Screenshot of systeme.io Custom domains (verified)

Store in `[Client Drive]/Backups/domain/`

---

## 6. Recovery scenarios

| Scenario | Recovery |
|----------|----------|
| Accidental lecture delete | Re-upload from media backup |
| Funnel broken | Restore from duplicated funnel |
| Lost contacts | Re-import CSV export |
| Domain issue | Reference DNS screenshots; contact Namecheap support |

---

## 7. Recommended schedule

| Task | Frequency |
|------|-----------|
| Contacts export | Monthly |
| Media download | After each new upload |
| Funnel duplicate before edits | Each major edit |
| Full review | Quarterly |
