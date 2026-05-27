# SOVENROC.com — DNS Setup (Do This First)

**Domain:** sovenroc.com (Namecheap)  
**systeme.io workspace:** nickhoakley.systeme.io  
**Target live URL:** https://www.sovenroc.com

---

## Step 1 — systeme.io (5 min)

1. Log in to **nickhoakley** workspace on systeme.io
2. Profile → **Settings** → **Custom domains**
3. **Add domain** → enter: `www.sovenroc.com` → Save
4. **Screenshot the two CNAME values** from the popup — they are unique to your account

---

## Step 2 — Namecheap Advanced DNS (10 min)

1. Namecheap → **Domain List** → **Manage** sovenroc.com → **Advanced DNS**

### Record 1 — WWW

| Type | Host | Value |
|------|------|-------|
| CNAME | `www` | *(paste from systeme.io popup — e.g. `xxxx.cloudfront.net.`) |

### Record 2 — SSL validation

| Type | Host | Value |
|------|------|-------|
| CNAME | *(prefix only, from systeme.io)* | *(full validation target from systeme.io)* |

### Record 3 — Root redirect

| Type | Host | Value |
|------|------|-------|
| URL Redirect (301) | `@` | `https://www.sovenroc.com` |

**Or** if redirect fails, use **ALIAS** record:

| Type | Host | Value |
|------|------|-------|
| ALIAS | `@` | *(same target as www CNAME)* |

### Remove conflicts

Delete old parking page A/CNAME records on `@` and `www` if present.

---

## Step 3 — Verify (wait 15 min – 48 hrs)

1. systeme.io → Custom domains → verify green checkmark
2. Test: https://www.sovenroc.com
3. Test: http://sovenroc.com → should redirect to www

---

## While DNS propagates

Build funnels and course on **nickhoakley.systeme.io**, then:

1. Open each funnel → Settings → change domain to `www.sovenroc.com`
2. Publish again

---

## Final URLs (after funnels built)

| Page | URL |
|------|-----|
| Homepage | https://www.sovenroc.com |
| Free course (QR) | https://www.sovenroc.com/free-course |
| Email opt-in | https://www.sovenroc.com/bonus-template |
| Thank you | https://www.sovenroc.com/thank-you |

Generate QR after `/free-course` is live:

```bash
python3 scripts/generate_qr.py \
  --url "https://www.sovenroc.com/free-course" \
  --output assets/qr/book-course-qr.png
```

---

## Email DNS (after site works)

systeme.io → Settings → Emails → Authenticate `sovenroc.com`  
Add CNAME/TXT records in Namecheap Advanced DNS.

Contact email suggestion: `support@sovenroc.com` or `nick@sovenroc.com` (confirm with client).
