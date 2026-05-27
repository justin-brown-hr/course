# Step 9 — Testing Checklist

Complete all tests before handoff. Record results in [`test-report.md`](test-report.md).

---

## 1. QR → Free course flow

| # | Test | Device | Pass? | Notes |
|---|------|--------|-------|-------|
| 1.1 | Scan QR code with phone camera | Mobile | | |
| 1.2 | Lands on `https://www.sovenroc.com/free-course` | Mobile | | |
| 1.3 | HTTPS padlock valid | Mobile | | |
| 1.4 | Submit enrollment form (name + email) | Mobile | | |
| 1.5 | Redirected to course / thank you | Mobile | | |
| 1.6 | Can access all course modules (full access) | Mobile | | |
| 1.7 | Repeat 1.1–1.6 on desktop | Desktop | | |

---

## 2. Mobile UX

| # | Test | Pass? | Notes |
|---|------|-------|-------|
| 2.1 | Homepage readable, no horizontal scroll | | |
| 2.2 | Logo/header displays correctly | | |
| 2.3 | CTA buttons tappable | | |
| 2.4 | Video plays in course lecture | | |
| 2.5 | PDF download works | | |
| 2.6 | Legal pages readable | | |

---

## 3. Email funnel

| # | Test | Pass? | Notes |
|---|------|-------|-------|
| 3.1 | Opt-in at `/bonus-template` succeeds | | |
| 3.2 | Thank-you page displays | | |
| 3.3 | Lead magnet email received (< 5 min) | | |
| 3.4 | PDF/link in email works | | |
| 3.5 | Contact tagged `book-lead-magnet` | | |
| 3.6 | Unsubscribe link works | | |
| 3.7 | Welcome follow-up emails (if enabled) | | |

---

## 4. Analytics

| # | Test | Pass? | Notes |
|---|------|-------|-------|
| 4.1 | GA4 Realtime shows homepage visit | | |
| 4.2 | Realtime shows opt-in page visit | | |
| 4.3 | Realtime shows course page visit | | |

---

## 5. Domain & SSL

| # | Test | Pass? | Notes |
|---|------|-------|-------|
| 5.1 | `sovenroc.com` redirects to `www` | | |
| 5.2 | SSL certificate valid | | |
| 5.3 | No mixed content warnings | | |

---

## 6. Admin access

| # | Test | Pass? | Notes |
|---|------|-------|-------|
| 6.1 | Second admin can log in | | |
| 6.2 | Can edit course / funnel | | |
| 6.3 | Cannot access payment gateway | | |
| 6.4 | Cannot access custom domains | | |

---

## 7. Payments (test mode)

| # | Test | Pass? | Notes |
|---|------|-------|-------|
| 7.1 | Stripe/PayPal shows connected | | |
| 7.2 | Test checkout completes (if test product created) | | |

---

## Sign-off

- Tester name: _______________
- Date: _______________
- All critical tests passed: [ ] Yes  [ ] No — list blockers below

**Blockers:**

1. 
2. 
