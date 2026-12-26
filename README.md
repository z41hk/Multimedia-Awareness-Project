# BAXU1133 Cybersecurity Awareness Campaign

**Phishing Awareness for Corporate Procurement, Finance & Admin Staff**

---

## About This Repository

This project is a **awareness-only submission** for BAXU1133: Cybersecurity Awareness. It contains no active phishing infrastructure, credential harvesters, or live command-and-control material.

### Campaign Scope

| Aspect | Details |
|---|---|
| Target audience | Corporate Procurement, Finance, and Admin staff |
| Theme | Document-lure phishing via vendor RFPs, invoices, facilities renewals |
| Primary behaviour | Pause → Verify → Report |
| IOCs | All **defanged** (e.g., `example[.]com`) — not live URLs |

### Defanged IOCs

The following indicators appear **only** in their defanged form throughout this repo:

- `radiantcomm[.]com`
- `buenavistagardenmaintenancegroup[.]horiznventure[.]cfd`
- `donation[.]shiomioshou[.]sa[.]com`

Do **not** undeffang these or use them in real testing.

---

## Project Structure

| Path | Purpose |
|---|---|
| `docs/project-report.md` | Full written report: persona, threat analysis, concept notes, storyboard |
| `media/README.md` | ffmpeg commands to normalize audio (-16 LUFS) and video (1080p H.264) |
| `media/` | Place final audio/video files here before upload to Google Drive |
| `dist/` | PDF report and Google Sites embed HTML |
| `scripts/` | `build_report_pdf.py` — converts markdown report to PDF |
| `site-embed/` | Standalone HTML prototype for Google Sites embedding |
| `QA_CHECKLIST.md` | Submission verification checklist |

---

## Deployment

### Vercel (Manual)

1. Ensure you're logged into [vercel.com](https://vercel.com)
2. **Import** this repository
3. Set **Root Directory** to `site-embed/`
4. Click **Deploy**

Result: `https://<team-name>.vercel.app`

### GitHub Pages (Alternative)

1. Push this repo to GitHub
2. Go to **Settings → Pages**
3. Deploy from `main` branch → `site-embed/` folder

---

## Google Sites Integration

**Option A — Whole-page embed**

| Setting | Value |
|---|---|
| Embed type | `Insert → Embed → Embed code` |
| Code | `<iframe src="https://baxu1133-phishing-campaign.vercel.app" width="100%" height="800px" style="border:none;"></iframe>` |

**Option B — Native sections**

Use the section content in `site-embed/README.md` to rebuild via Google Sites native blocks (Hero, Threat Brief cards, Media Gallery, Group Info table).

---

## Assets Upload to Google Drive

Before publishing, upload these to Google Drive and set **Anyone with the link → Viewer**:

| File | Location |
|---|---|
| Poster | `assets/Multimedia Final Project Poster.jpeg` |
| Audio | `media/radio.mp3` or `media/radio.wav` |
| Video | `media/awareness_video.mp4` |
| PDF Report | `dist/BAXU1133_Phishing_Awareness_Report.pdf` |

---

## Team Contributions

| Member | Role |
|---|---|
| Member A | Campaign lead / persona / copy / radio script |
| Member B | Design / poster / visual system |
| Member C | Motion / AV / video editing / audio export |
| Member D | Web / QA / Google Sites setup / PDF generation |

---

## AI Usage Disclosure

AI tools were used for:
- Layout scaffolding
- Plain-language copy editing
- Build-script generation

Human work includes:
- Audience persona research and writing
- Threat narrative and defensive recommendations
- Poster design, video storyboard, radio script creation
- Academic content and submission approval

AI was **never** used to generate credential harvesters, obfuscated lures, exploit code, or live C2.

---

## Security Note

This repository is for **educational purposes only**. Do not use any content for unauthorized testing, red-team simulations, or malicious activity.
