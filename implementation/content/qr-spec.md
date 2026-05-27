# QR Code — Print Specification

Deliver these files to the client for book printing.

---

## Files

| File | Use |
|------|-----|
| `assets/qr/book-course-qr.png` | Print in book (300 DPI minimum) |
| Target URL | `https://www.sovenroc.com/free-course` |

---

## Print recommendations

| Setting | Recommendation |
|---------|----------------|
| Minimum size | **1 inch × 1 inch** (2.5 cm) in print |
| Recommended size | **1.25–1.5 inch** square for easy phone scanning |
| Quiet zone | Leave white margin around QR (至少 4 modules) |
| Color | Black QR on white background (best scan reliability) |
| Format for printer | PNG or PDF at 300 DPI |

---

## Placement in book

Suggested locations:

- Inside back cover
- Last page of book
- Dedicated "Bonus Resources" page with short instruction:

> **Scan for your free bonus course**  
> Use your phone camera to scan this code and get instant access to templates, videos, and downloads.

---

## Testing before print

1. Print a test copy on desktop printer
2. Scan with iPhone and Android
3. Confirm lands on enrollment page over Wi‑Fi and cellular

---

## If URL changes later

1. Update funnel URL in systeme.io
2. Regenerate QR: `python scripts/generate_qr.py --url "NEW_URL"`
3. Client updates print files for future print runs; consider sticker for existing inventory
