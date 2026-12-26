# Google Sites Build Guide — BAXU1133
## If It Looks Phishy, Don't Click It

**Local preview:** `site-embed/index.html`  
**Embeds folder:** `dist/gsites-embeds/`  
**Google Sites URL placeholder:** `https://sites.google.com/view/REPLACE-WITH-PUBLIC-SITE`

---

## Design tokens (use these everywhere)

| Token | Hex | Where used |
|---|---|---|
| Navy (primary bg) | `#0B1F3A` | Site header, nav bar, table headers, footer |
| Slate | `#1A2740` | Hero gradient mid-stop |
| Slate-2 | `#24344F` | Nav hover bg |
| Amber (accent) | `#E0A106` | Left-border on headings, button fills, card top-borders |
| Gold (highlight) | `#F0C14B` | Badge text, nav active text, SOC tag text |
| Paper (page bg) | `#F4F1E8` | Page background, brief-card bg |
| Card white | `#FFFFFF` | Content cards |
| Ink (body text) | `#1C2330` | All body copy |
| Muted | `#5C6B7A` | Small notes, captions |
| Rule line | `#D7DDE5` | Table borders, card borders |

**Font stack (Google Sites "Custom" or closest native):**  
- Headings: **Montserrat Bold** (or Google Sites "Oswald" / "Raleway")  
- Body: **Open Sans Regular** (or Google Sites default sans-serif)  
- Monospace (code snippets): **Courier New** / Roboto Mono

---

## Site structure

Google Sites top navigation — four pages in this order:

| # | Page name in Google Sites | Maps to HTML panel |
|---|---|---|
| 1 | Home | `#home` + hero section |
| 2 | Threat Brief | `#threat` |
| 3 | Media Gallery | `#media` |
| 4 | Report & Team | `#report` |

---

## Page 1 — Home

### 1A. Site header / navigation

Google Sites path: **Themes → Header type → Banner**

| Setting | Value |
|---|---|
| Header background colour | `#0B1F3A` |
| Header text colour | `#FFFFFF` |
| Accent / underline colour | `#E0A106` |
| Navigation link colour | `#E8EEF7` |
| Navigation link hover | `#F0C14B` |
| Site name text | `BAXU1133 Multimedia System` |

Add nav pages in order: **Home · Threat Brief · Media Gallery · Report & Team**

---

### 1B. Hero section

Google Sites path: **Insert → Header image** (or use a full-width "Banner" section with a dark overlay)

**Left column — copy block**

Exact copy to paste into a Text block:

```
BAXU1133 · MULTIMEDIA SYSTEM · AWARENESS CAMPAIGN
```
*(Style: Small caps / uppercase, colour `#E0A106`, letter-spacing wide)*

```
Audience: Corporate Procurement, Finance & Admin Staff
```
*(Style: pill/badge — use a coloured Text block with background `rgba(224,161,6,0.15)`, border `#E0A106`, text `#F0C14B`, rounded. In Sites, approximate with a coloured Divider or a 1-cell Table with amber border.)*

**H1 headline** (Heading 1, Montserrat Bold or largest heading style):
```
If It Looks Phishy, Don't Click It
```

**Subheading / slogan** (Heading 3 or large body, colour `#E8EEF7` on dark bg):
```
Don't get reeled in — Always check before click.
High-level document-lure phishing awareness. No live links. No login pages.
```

**CTA button** — Insert → Button:
- Label: `Read the threat brief`
- Link: Threat Brief page
- Button colour: `#E0A106`
- Text colour: `#0B1F3A`
- Font weight: Bold

**Right column — poster**

Insert → Drive image:
- File: `Multimedia Final Project Poster.jpeg`
- Sharing: **Anyone with the link can view**
- Size: Full column width, no crop
- Alt text: `Campaign poster: If It Looks Phishy, Don't Click It — phishing awareness for procurement, finance, and admin staff`

> **Permission reminder:** In Google Drive, right-click the JPEG → Share → Change to "Anyone with the link" → Viewer. Then Insert into Sites.

---

### 1C. Three-card summary strip

Insert a **3-column layout** (Insert → Layout → 3 columns). In each column add a Text block with a top amber border line (use a thin full-width Divider coloured `#E0A106` above each card, or a Table row).

**Card 1 — Who it's for**
Heading: `Who it's for`
Body:
```
Procurement, Finance, and Admin teams handling vendor documents and payment packs.
```

**Card 2 — What you will see**
Heading: `What you will see`
Body:
```
Poster, 25–30s radio, 30–60s video, and a three-step verification checklist.
```

**Card 3 — What this is not**
Heading: `What this is not`
Body:
```
Not a lure kit, OAuth demo, credential form, or live command-and-control page.
```

Card styling:
- Background: `#F4F1E8`
- Top border: 4px solid `#E0A106`
- Border radius: 8px (Sites does not support this natively; use the default card)
- Heading colour: `#0B1F3A`

---

## Page 2 — Threat Brief

### Section heading

Heading 2, left amber border (approximated by a coloured Divider to the left or a 2-cell table with a 4px amber first cell):

```
Executive Threat Brief
```

Small note text below (Normal text, colour `#5C6B7A`):
```
Summarised from TP SOC reporting for awareness only. Staff-facing. No exploit steps, payloads, or live indicators.
```

---

### Three SOC brief cards

Insert → Layout → 3 columns. Each column:

**Column 1 — SOC A**

Tag (small navy pill, gold text — use a 1-cell Table with navy bg):
```
SOC A
```
Heading 3:
```
Trusted-sender RFP lures
```
Body:
```
Messages that look like a known buyer or vendor RFP can push a "review / sign-in" button. The goal is a fake sign-in popup that copies familiar branding. Staff should never enter work credentials from a document or unexpected prompt.
```

**Column 2 — SOC B**

Tag: `SOC B`  
Heading 3: `HTML smuggling & CAPTCHA cloaking`  
Body:
```
Some lures hide behind an HTML file or a CAPTCHA / Turnstile gate so a static mailbox scan sees little. Treat unexpected HTML attachments and "prove you are human" pages on vendor mail as a stop condition — close, do not complete the puzzle to "see the file".
```

**Column 3 — SOC C**

Tag: `SOC C`  
Heading 3: `3-step verification`  
Body (ordered list):
```
1. Check the real URL — hover / long-press; read the actual domain, not the display name.
2. Confirm out-of-band — call or message a number already in the vendor record, not in the email.
3. Report via the mail client — use Report phishing / Report message. Do not forward widely.
```

> **Embed the interactive checklist here too:**  
> Insert → Embed → paste the contents of `dist/gsites-embeds/verification-checklist.html`  
> Set iframe height to **320px** in Sites.

---

## Page 3 — Media Gallery

### Section heading

Heading 2:
```
Campaign Media
```

---

### Radio advertisement

Insert → Layout → 2 columns.

**Left column — audio**

Heading 3:
```
Radio Advertisement · 25–30s
```

Small note (colour `#5C6B7A`):
```
Drive audio file (MP3 or WAV). Share: Anyone with the link can view. Loudness −16 LUFS.
```

Embed audio via Google Drive:
1. Upload `radio.mp3` (or `radio.wav`) to Drive.
2. Right-click → Share → Anyone with the link → Viewer.
3. In Sites: Insert → Drive → select the audio file.
4. Resize the embed block to full column width.

> **Permission reminder:** If the audio embed shows "Sign in required", the sharing is still restricted. Re-check Drive sharing settings and republish the Site.

Transcript embed (paste below the audio block):
- Insert → Embed
- Paste entire contents of `dist/gsites-embeds/radio-transcript.html`
- Set iframe height to **280px**

**Transcript text** (also paste as plain text in a collapsible Text block as fallback):
```
If a vendor RFP, invoice, or HTML attachment asks you to sign in or pay — pause.
Check the real web address. Call a number you already have.
Then tap Report in your mail app.
Procurement, Finance, Admin: if it looks phishy, don't click it.

BAXU1133 Multimedia System.
```

---

### AI awareness video

**Right column — video**

Heading 3:
```
AI Awareness Video · 30–60s
```

Small note:
```
Drive video (1080p H.264 MP4). Share: Anyone with the link can view. No login UI on screen.
```

Embed video via Google Drive:
1. Upload `awareness_video.mp4` to Drive.
2. Right-click → Share → Anyone with the link → Viewer.
3. In Sites: Insert → Drive → select the MP4.
4. Resize to full column width.

Scene summary (Normal text, bold lead):
```
Scene summary: desk notification → staff pause on a document lure → check the real URL → out-of-band call → report in the mail client → end card with campaign slogan.
```

> **Permission reminder:** Google Sites Drive embeds require Viewer access on the file, not just the folder. Set permissions on each individual file.

---

## Page 4 — Report & Team

### Section heading

Heading 2:
```
Deliverables & Group Info
```

---

### Report PDF download button

Insert → Button:
- Label: `View Project Report PDF`
- Link: Google Drive share link for `BAXU1133_Phishing_Awareness_Report.pdf`
- Button colour: `#E0A106`
- Text colour: `#0B1F3A`
- Font weight: Bold

Steps to get the Drive link:
1. Upload `BAXU1133_Phishing_Awareness_Report.pdf` to Drive.
2. Right-click → Share → Anyone with the link → Viewer → Copy link.
3. Paste that link as the button URL.

Small note below button:
```
Permission: Anyone with the link can view. Opens in Google Drive viewer.
```

---

### Four-member group table

Insert → Table → 4 columns × 5 rows (1 header + 4 members).

Header row background: `#0B1F3A` | Header text: `#FFFFFF`

| Name | Student ID | Role | Deliverable |
|---|---|---|---|
| Member A | *(replace)* | Campaign lead | Copy, persona, radio script |
| Member B | *(replace)* | Design | Poster, visual system |
| Member C | *(replace)* | Motion / AV | Video and radio export |
| Member D | *(replace)* | Web / QA | Google Sites, permissions, QA |

Replace every "Member X" cell and Student ID with real names and IDs before submission.

---

### AI usage disclosure

Heading 3:
```
AI Usage Disclosure
```

Body:
```
AI tools were used to scaffold layout and tighten awareness copy. Humans recorded VO, designed the poster, edited video, and remain responsible for academic content. AI was not used to build credential pages, obfuscated lures, or live C2.
```

---

### Test playback & permissions callout

Insert a coloured section (background `#FFF8E6`, border `#EFD48A`) or a Table with 1 cell:

Heading 3:
```
Test Playback & Permissions
```

Ordered list:
```
1. Every Drive file (poster JPEG, MP3/WAV, MP4, PDF) is set to "Anyone with the link can view".
2. Open the Site in an incognito window or a second account — poster, audio, video, and PDF must load without a login prompt.
3. Audio plays 25–30s; video plays 30–60s; poster is high-resolution and not cropped.
4. No undeffanged IOC, no password field, no OAuth replica appears anywhere on this Site.
```

---

## Footer

Google Sites path: **Page settings → Footer**

Left text:
```
If It Looks Phishy, Don't Click It · Don't get reeled in — Always check before click
```

Right text:
```
BAXU1133 Multimedia System · awareness only
```

Footer background: `#0B1F3A`  
Footer text colour: `#D5DEEA`  
Footer link colour: `#E0A106`

---

## Drive file checklist — set ALL to "Anyone with the link can view"

| File | Drive upload name | Sharing |
|---|---|---|
| Poster | `Multimedia Final Project Poster.jpeg` | ✅ Anyone with link – Viewer |
| Radio | `radio.mp3` or `radio.wav` | ✅ Anyone with link – Viewer |
| Video | `awareness_video.mp4` | ✅ Anyone with link – Viewer |
| PDF report | `BAXU1133_Phishing_Awareness_Report.pdf` | ✅ Anyone with link – Viewer |
| Transcript embed | `radio-transcript.html` (paste inline, no Drive needed) | — |
| Checklist embed | `verification-checklist.html` (paste inline, no Drive needed) | — |

> After uploading and sharing, test every link in an incognito window **before** submitting.
