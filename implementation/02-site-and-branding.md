# Step 2 — Site Structure & Branding

**Goal:** Simple homepage for book buyers, navigation to course + legal pages, logo/header applied.

---

## Recommended site map

```
www.sovenroc.com/              → Home (book + free course CTA)
www.sovenroc.com/free-course   → Course enrollment / access (QR target)
www.sovenroc.com/bonus-template → Email opt-in funnel entry
www.sovenroc.com/thank-you     → Post opt-in thank you
/privacy-policy
/terms-of-service
/disclaimer
```

---

## Part A — Create homepage (Funnel or Site page)

### Option 1 — Single landing funnel (recommended for simplicity)

1. **Funnels** → **Create**
2. Goal: **Build an audience** or start blank
3. Name: `Homepage`
4. Domain: `www.sovenroc.com`
5. First step URL path: `/` or `/home`
6. Choose a clean single-column template
7. Edit page — see copy in [`content/pages/homepage.md`](content/pages/homepage.md)

### Option 2 — Blog / site builder

1. **Sites** (or **Blogs** if using blog as main site)
2. Create site on custom domain
3. Add homepage + footer links

---

## Part B — Apply branding

1. Upload logo: **Media storage** → upload `logo.png`
2. On each page editor:
   - Replace header image with logo
   - Set colors from `config/project-config.yaml` → `branding`
   - Set fonts (Montserrat headings, Open Sans body — or client preference)
3. Add favicon if client provides one (Settings → Site or page SEO settings)

### Header checklist

- [ ] Logo visible on mobile and desktop
- [ ] Nav links: Home | Free Course | Get Bonus Template
- [ ] Footer links to legal pages (add after Step 6)

---

## Part C — Homepage content blocks

Use this structure in the page builder:

1. **Hero** — Headline + subheadline + primary CTA → `/free-course`
2. **For book readers** — Short paragraph + secondary CTA
3. **What's inside the free course** — Bullet list (templates, videos, bonus)
4. **Email bonus** — CTA → `/bonus-template`
5. **About the author** — Photo + bio (placeholder if pending)
6. **Footer** — Copyright, legal links, contact email

Full copy: [`content/pages/homepage.md`](content/pages/homepage.md)

---

## Part D — Mobile check

In page editor, toggle **mobile view** and verify:

- [ ] Logo scales correctly
- [ ] CTAs are thumb-friendly (large buttons)
- [ ] Text readable without horizontal scroll

**Screenshot for client:** Homepage desktop + mobile preview.
