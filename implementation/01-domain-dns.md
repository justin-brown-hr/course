# Step 1 — Connect Namecheap Domain to systeme.io

**Goal:** `https://www.sovenroc.com` loads your systeme.io site with valid SSL.

**Client details:**
- systeme.io workspace: `nickhoakley.systeme.io` (works now while DNS propagates)
- Namecheap domain: `sovenroc.com`

---

## Part A — Add domain in systeme.io

1. Log in to **systeme.io**.
2. Click your **profile picture** → **Settings**.
3. Open **Custom domains**.
4. Click **Add domain**.
5. Enter: `www.sovenroc.com` (must include `www`).
6. Click **Save**.
7. A popup shows **two CNAME records** — keep this open or screenshot it.  
   **Use these exact values** (yours will differ from any example):

   | Record | Host (Namecheap) | Value (Target) |
   |--------|------------------|----------------|
   | CNAME 1 | `www` | e.g. `d1hsnhtev7c1t3.cloudfront.net.` |
   | CNAME 2 | `_abc123...` (prefix only) | e.g. `_xyz...acm-validations.aws.` |

---

## Part B — Add DNS records in Namecheap

1. Go to [Namecheap Domain List](https://ap.www.namecheap.com/domains/list/).
2. Click **Manage** next to your domain.
3. Open **Advanced DNS** tab.

### B1 — WWW CNAME

1. **Add New Record** → Type: **CNAME Record**
2. Host: `www`
3. Value: *(paste CNAME 1 from systeme.io)*
4. TTL: Automatic
5. Save (green checkmark)

> If a `www` CNAME already exists, **edit** it to the systeme.io value.

### B2 — SSL validation CNAME

1. **Add New Record** → Type: **CNAME Record**
2. Host: *(only the part before `.sovenroc.com` from CNAME 2)*
3. Value: *(full validation target from systeme.io)*
4. Save

### B3 — Root domain (@) → www

**Option A — URL Redirect (try first)**

1. **Add New Record** → Type: **URL Redirect Record**
2. Host: `@`
3. Value: `https://www.sovenroc.com`
4. Redirect type: **Permanent (301)**
5. Save

**Option B — ALIAS (if redirect fails or HTTPS issues)**

1. **Add New Record** → Type: **ALIAS Record**
2. Host: `@`
3. Value: *(same as CNAME 1 target, e.g. `d1hsnhtev7c1t3.cloudfront.net.`)*
4. TTL: Automatic
5. Save

### B4 — Remove conflicts

Delete or disable old records that conflict:

- Old `A` record on `@` pointing elsewhere
- Old `www` CNAME to previous host
- Parking page records if unused

---

## Part C — Email DNS (do after site domain works)

For email marketing from `@sovenroc.com`:

1. systeme.io → **Settings** → **Emails** → **Authenticate your domain**
2. Enter `sovenroc.com` → Save
3. Copy all **CNAME** and **TXT** records shown
4. Add each in Namecheap **Advanced DNS** (Host = prefix only before domain)
5. Optional deliverability: add TXT record  
   - Host: `_dmarc`  
   - Value: `v=DMARC1; p=none;`

Wait up to **24–48 hours** for verification.

---

## Part D — Verify

1. systeme.io → Custom domains → click **Verify** / refresh status until green.
2. Open `https://www.sovenroc.com` in browser (incognito).
3. Until DNS is live, build/test on `https://nickhoakley.systeme.io` then switch funnel domains to `www.sovenroc.com`.
3. Confirm padlock (HTTPS) shows.

**Screenshot for client:** Namecheap DNS list + systeme.io domain verified.

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Domain not verifying after 2h | Double-check Host fields — no full domain in Host, only prefix |
| SSL pending | Ensure validation CNAME is exact; wait up to 48h |
| Root doesn't redirect | Switch from URL Redirect to ALIAS |
| Email auth fails | Re-copy records; no trailing spaces; TTL automatic |

**Free alternative:** systeme.io support can configure DNS for free if client shares Namecheap login — [request form](https://help.systeme.io/article/10278-how-to-request-a-free-dns-setup-from-systeme-io-support).
