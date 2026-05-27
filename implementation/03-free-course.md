# Step 3 — Free Course (QR Entry Point)

**Goal:** Book readers scan QR → land on enrollment page → get instant full access to course content.

---

## Part A — Create the course

1. Go to **Products** → **Courses** (or **Assets** → **Courses** depending on UI version)
2. Click **Add a new course** / **Create**
3. Fill in:

   | Field | Value |
   |-------|-------|
   | Name | `Free Bonus Course for [Book Title] Readers` |
   | Domain | `www.sovenroc.com` |
   | URL path | `free-course` |
   | Theme | Pick clean, readable theme |

4. Click **Save**

---

## Part B — Build module structure

Follow [`content/course-outline.md`](content/course-outline.md).

For each module:

1. Click **Add module** → name it → Save
2. Inside module, **Add lecture** for each lesson
3. Choose lecture template (video page, download page, or blank)
4. **Activate** each lecture and the course when content is ready

### Lecture types

| Type | How to add in systeme.io |
|------|--------------------------|
| Video | Upload to media library → embed in lecture page |
| Download | Add file block / download button → link PDF or ZIP |
| Image gallery | Image blocks in lecture |
| Text | Text block for instructions |

### Access settings

For book QR flow use **Full access** (instant access to all modules):

1. Course settings → **Access** / enrollment options
2. Set price: **Free** (`0`)
3. Access type: **Full access**

---

## Part C — Enrollment funnel (QR destination)

Create a dedicated funnel step or page at `/free-course`:

1. **Funnels** → **Create** (or add step to existing funnel)
2. Name: `Free Course - Book QR`
3. Domain: `www.sovenroc.com`
4. Path: `free-course`
5. Page type: **Order form** (even for free — set price $0)

### Order form settings

1. Add offer → **Digital product** → select your free course
2. Price: `0`
3. Require account creation: **Yes** (so students can return to course)
4. Collect: Name + Email (minimum)

### Automation — grant course access on signup

1. Select the order form step
2. Open **Automation rules**
3. Add rule: **Funnel step / form subscribed** (or **Sale completed** for $0)
4. Action: **Grant access to course** → select free course
5. Optional: Add tag `book-reader`

### Thank you / redirect

After enrollment, redirect to:

- Course classroom URL, or
- Custom thank-you page with “Go to course” button

---

## Part D — QR code

Once URL is live:

```bash
cd /home/user/work/Course
pip install qrcode[pil]
python scripts/generate_qr.py \
  --url "https://www.sovenroc.com/free-course" \
  --output assets/qr/book-course-qr.png
```

Deliver to client:

- PNG (print) + SVG if needed
- Spec: [`content/qr-spec.md`](content/qr-spec.md)

---

## Part E — Placeholder content (client assets pending)

If videos/graphics not ready:

1. Add “Coming soon” text lectures with expected upload date
2. Upload any available templates/PDFs now
3. Use stock placeholder image in welcome lecture
4. Document in handoff how client replaces placeholders

**Screenshot for client:** Course outline in dashboard + enrollment page preview + sample QR.
