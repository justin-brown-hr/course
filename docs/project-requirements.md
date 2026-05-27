# Project Requirements — systeme.io Website & Free Course

**Source:** Client job brief (`detail.md`) + discovery call (`callScript.md`)  
**Platform:** [systeme.io](https://systeme.io) (explicitly **not** WordPress)  
**Target timeline:** 5 working days (excluding Sundays)  
**Communication:** Freelancer platform chat + voice calls; daily screenshot progress updates

---

## 1. Project summary

Build a simple marketing website on systeme.io for an author who sells a physical/digital **book**. Readers scan a **QR code** in the book to reach a **free course** on the site. The site also runs a **light email capture funnel** (e.g. bonus template for signing up). The client will supply logo, partial graphics, and course assets over time; the freelancer completes setup, integrations, compliance pages, testing, admin access, and **handoff training** so the client can manage content independently.

**Call clarification:** Scope is intentionally simple—landing/capture, book-audience marketing, one free course entry path, one email opt-in funnel—not a complex custom app.

---

## 2. Goals & success criteria

| Goal | Success criteria |
|------|------------------|
| Book → course path | QR code resolves to correct URL; user reaches free course without friction |
| Lead capture | Email signup funnel works; subscriber receives expected automation |
| Brand presence | Custom domain live; logo/header and basic branding applied |
| Measurability | Analytics/tracking connected and reporting |
| Future revenue | Payment gateway configured for later paid courses/products |
| Compliance | Required legal pages published and linked |
| Operations | Second admin added; client trained; backup/export documented |
| Quality | Full test pass on mobile + desktop; email delivery verified |

**Client acceptance:** All deliverables completed, files/source materials handed over, client accepts work → single milestone release (per client terms).

---

## 3. Stakeholders & access

| Role | Responsibility |
|------|----------------|
| **Client** | systeme.io account owner (enterprise); domain at **Namecheap**; provides logo, images, course files, legal copy (or approves drafts), systeme.io invite to freelancer email |
| **Freelancer** | Full setup, configuration, testing, documentation, tutorial recordings, daily screenshots |
| **Secondary admin** | Client-designated user; course/site management only—limited exposure to billing/sensitive account data where platform allows |

**Access prerequisite (from call):** Client sends **systeme.io collaborator invite** to freelancer’s email before build work starts.

**Domain prerequisite:** Domain registered at Namecheap; DNS pointed to systeme.io (freelancer assists or performs with client approval).

---

## 4. Scope of work

### 4.1 Domain & site foundation

- [ ] Connect custom domain from Namecheap to systeme.io (DNS records: A/CNAME per systeme.io docs)
- [ ] Verify SSL/HTTPS on primary domain
- [ ] Basic site structure: home/landing, course access, legal pages, funnel pages as needed
- [ ] Install client **logo** and **header**; apply basic branding (colors/fonts if assets provided)

### 4.2 Free course (QR entry)

- [ ] Create free course in systeme.io with clear public/access URL suitable for QR
- [ ] Generate **QR code** linking to free course landing or enrollment page
- [ ] Structure course: modules/lessons for **videos**, **images**, **downloadable templates**, **bonus content**
- [ ] Upload and organize initial content client provides; placeholder structure for assets still in progress
- [ ] Configure access so book readers can enroll/access **easily** (minimal steps)

**Note:** Client may add/replace graphics and videos during and after setup—freelancer documents how to do this (see §4.9).

### 4.3 Email marketing funnel

- [ ] Build **simple email capture funnel** (call: small template/download in exchange for email)
- [ ] Connect opt-in forms to mailing list/tags
- [ ] Set up **email automation** (welcome sequence, delivery of lead magnet if applicable)
- [ ] Align messaging with book buyer audience

### 4.4 Analytics & tracking

- [ ] Connect **Google Analytics** (or agreed alternative tracking) to site/funnel pages
- [ ] Confirm key events/pages track correctly (course visit, opt-in, thank-you)

### 4.5 Payments (future-ready)

- [ ] Configure **payment processing** (Stripe/PayPal/etc. per systeme.io) for **future** paid courses/products
- [ ] Do not necessarily launch paid offers unless client provides products—setup and test mode verification required

### 4.6 Legal & compliance pages

Create and publish (client may supply final legal text; freelancer can use templates with client review):

- [ ] Terms of Service  
- [ ] Privacy Policy  
- [ ] User Agreement (if distinct from ToS)  
- [ ] Disclaimers and other pages required for course/email marketing compliance  
- [ ] Footer/site navigation links to all legal pages

### 4.7 Multi-user administration & security

- [ ] Add **second admin/user** for site/course management
- [ ] Document how to **add/remove** user access safely
- [ ] Apply platform permissions so admins **cannot** access sensitive billing/account data where systeme.io supports role separation
- [ ] Brief client on security best practices (passwords, 2FA if available)

### 4.8 Backup & export

- [ ] Define **backup/export process** for course content and customer/contact data (systeme.io export features + recommended cadence)
- [ ] Deliver short written SOP for client

### 4.9 Training & handoff (required)

- [ ] **Live or recorded screen-share tutorials** covering:
  - Adding/changing **graphics** and **videos**
  - Managing **lessons**, **downloads**, **images**
  - **Emails** and automation edits
  - Adding **future course products** (free and paid)
  - **Customer/student access** management
- [ ] Record **short tutorial videos** for post-setup self-service
- [ ] Show how to update QR destination if course URL changes (if applicable)

---

## 5. Out of scope (unless agreed in writing)

- Custom WordPress or non–systeme.io development
- Full graphic design / video production (client supplies or adds later)
- Legal advice—freelancer implements pages; attorney review is client’s responsibility
- Paid ad management, copywriting beyond basic funnel setup
- Work on **Sundays** (client does not communicate or expect work Sundays)

---

## 6. Client-provided inputs

| Item | Status (per brief/call) |
|------|-------------------------|
| systeme.io account + freelancer invite | Required before start |
| Domain (Namecheap) + registrar login or DNS delegation | Required |
| Logo | Available |
| Some images | Partial |
| Graphics & videos for site/course | **In progress**—freelancer sets structure; client fills in |
| Course files (templates, bonus PDFs, etc.) | As available |
| Book QR placement | Client prints QR; freelancer provides file/spec (URL, size, format) |
| Legal copy (optional) | Client draft or approve freelancer templates |
| Payment/business details for gateway | Required for payment setup |

---

## 7. Deliverables checklist

1. Live site on custom domain with branding  
2. Free course built and populated (structure + uploaded client assets)  
3. QR code file(s) + documented target URL  
4. Email capture funnel + automations  
5. Analytics connected  
6. Payment gateway configured (tested)  
7. Legal/compliance pages live  
8. Secondary admin configured + access guide  
9. Backup/export SOP  
10. Test report (QR, mobile, desktop, email)  
11. Tutorial video(s) + management cheat sheet  
12. **Daily screenshot updates** during 5-day build window  
13. All source/project files and credentials handoff per client copyright terms  

---

## 8. Testing requirements

| Test | Pass criteria |
|------|----------------|
| QR → course | Scan QR on phone; lands on correct page; enrollment/access works |
| Mobile | Layout, video playback, downloads usable on common mobile browsers |
| Desktop | Same flows on desktop browsers |
| Email opt-in | Form submits; confirmation/delivery received; automation triggers |
| Analytics | Real-time or debug hit visible for test traffic |
| Admin | Second user can manage content; cannot access restricted areas |
| Payments | Test transaction or sandbox confirmation (if gateway connected) |

---

## 9. Timeline & communication

| Item | Detail |
|------|--------|
| Duration | **5 days** from kickoff (working days; exclude Sundays) |
| Updates | **Daily screenshots** of progress |
| Calls | English; stable internet for voice chat as needed |
| Platform rules | Per call: keep project discussion on Freelancer chat/interview where required; client has enterprise account but offsite rules still apply to freelancer |
| Kickoff | Client posts formal project + milestone after call; freelancer begins after invite + milestone |

---

## 10. Commercial & legal terms (from client brief)

- Client owns **full exclusive copyright** to all work product, source files, images, and project files  
- **Single milestone** released only when all work is complete, delivered, and accepted  
- No partial milestone payments before full acceptance  
- Potential for **future projects** if quality meets expectations  

---

## 11. Assumptions & risks

| Assumption | Risk if false |
|------------|----------------|
| systeme.io supports all required features (multi-admin permissions, course downloads, QR-friendly URLs) | May need workaround or client plan upgrade |
| Client provides DNS access or makes Namecheap changes promptly | Domain go-live delayed |
| Client delivers course assets during 5-day window | Course may launch with placeholders; training covers uploads |
| Legal text approved quickly | Legal pages block launch until sign-off |
| One free course + one lead magnet funnel | Scope creep if more funnels/courses added without change order |

---

## 12. Recommended phase plan (5 days)

| Day | Focus |
|-----|--------|
| 1 | Access, domain DNS, site shell, branding, legal page drafts |
| 2 | Free course structure, initial uploads, QR generation |
| 3 | Email funnel + automations; analytics; payment gateway config |
| 4 | Second admin, permissions, backup SOP; client asset integration |
| 5 | Full testing (QR/mobile/email), tutorial recordings, final screenshots, handoff |

*Adjust if client assets or DNS propagate slowly.*

---

## 13. Open questions for client (before build)

1. Exact domain name and Namecheap access method?  
2. Final free course title, module outline, and access rules (open vs email-gated)?  
3. Lead magnet: which template/file for email signup?  
4. Preferred payment provider and country/currency?  
5. Legal copy: client-drafted or template + review?  
6. Second admin’s email and permission level?  
7. Brand colors/fonts if not in logo file?  
8. Google Analytics property ID (or create new)?  

---

## 14. Definition of done

Project is **done** when:

- All items in §4 and §7 are complete and accepted by client  
- §8 tests passed and documented  
- Client can independently add videos, images, downloads, lessons, emails, and new products per tutorials  
- All files and account documentation delivered  
- Client releases milestone per Freelancer agreement  
