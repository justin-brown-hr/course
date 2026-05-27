# Step 5 — Analytics & Payment Setup

---

## Part A — Google Analytics (GA4)

1. Create GA4 property at [analytics.google.com](https://analytics.google.com) (or use client's existing property)
2. Copy **Measurement ID** (`G-XXXXXXXXXX`) → update `config/project-config.yaml`
3. In systeme.io:
   - **Settings** → **Integrations** or page-level **Tracking**
   - Paste GA4 ID
   - If per-page: add Google Analytics block in funnel/site settings

### Verify tracking

1. Install [Google Analytics Debugger](https://chrome.google.com/webstore) or use GA **Realtime** report
2. Visit homepage, opt-in page, free course page
3. Confirm page views appear in Realtime

**Screenshot for client:** GA Realtime with test visit.

---

## Part B — Payment gateway (future paid products)

Client requirement: ready for future paid courses — **not necessarily live products yet**.

1. **Settings** → **Payment gateways** *(account owner only)*
2. Connect **Stripe** and/or **PayPal**
3. Use **test mode** first:
   - Stripe test card: `4242 4242 4242 4242`
   - Complete a $0 or test checkout if possible

### Create placeholder paid product (optional)

1. **Products** → duplicate free course structure as paid (unpublished)
2. Set price e.g. `$49` — keep **unpublished** until client ready
3. Document how client publishes later (see training doc)

> **Note:** Payment gateway settings are **owner-only**. Assistants/admins cannot see billing credentials — this meets the client's security requirement.

**Screenshot for client:** Payment gateway connected (hide secret keys).

---

## Part C — Other tracking (optional)

- **Facebook Pixel** — if client uses Meta ads later
- **Google Tag Manager** — if client prefers GTM container

Only add if client requests; GA4 is sufficient for MVP.
