# Course Site Project — systeme.io Implementation

Freelancer implementation kit for the client project described in [`docs/project-requirements.md`](docs/project-requirements.md).

## Quick start

1. Read client brief: [`docs/detail.md`](docs/detail.md) + [`docs/callScript.md`](docs/callScript.md)
2. Fill in [`config/project-config.yaml`](config/project-config.yaml)
3. Follow step-by-step guides in [`implementation/README.md`](implementation/README.md)
4. Track daily progress: [`implementation/progress-tracker.md`](implementation/progress-tracker.md)

## Folder structure

```
config/                 Project settings (domain, URLs, emails)
docs/                   Client brief, requirements, call notes
implementation/         Step-by-step runbooks (Day 1–5)
  content/              Copy-paste page, email, legal, training text
scripts/                QR code generator
assets/                 Branding + QR output (add client logo here)
```

## Execute in systeme.io + Namecheap

This repo cannot click buttons in external dashboards. You (freelancer) perform setup using:

- **systeme.io:** https://systeme.io/dashboard
- **Namecheap DNS:** Domain List → Manage → Advanced DNS

Start with [`implementation/01-domain-dns.md`](implementation/01-domain-dns.md).

## Generate QR code

After `/free-course` is live:

```bash
pip3 install qrcode[pil]
python3 scripts/generate_qr.py \
  --url "https://www.sovenroc.com/free-course" \
  --output assets/qr/book-course-qr.png
```

## Deliverables to client

See [`implementation/10-training-handoff.md`](implementation/10-training-handoff.md) for the full handoff checklist.
