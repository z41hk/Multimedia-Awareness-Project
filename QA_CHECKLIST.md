# BAXU1133 submission QA checklist

Tick every row before upload. This project is an **awareness campaign**. Fail the submission locally if any artefact harvests credentials, uses live IOC links, or includes C2 / lure-kit material.

## A. Written report (PDF)

- [ ] `docs/project-report.md` is complete (cover, segments, audience, persona, threat analysis, concept, poster notes, radio, storyboard, AI log, team table, Sites URL).
- [ ] PDF built: `dist/BAXU1133_Phishing_Awareness_Report.pdf`
- [ ] Command used: `python scripts/build_report_pdf.py`
- [ ] PDF opens, typography is readable, **page numbers** present
- [ ] Cover fields (names, IDs, institution, date) are no longer placeholders
- [ ] Google Sites URL on the cover is the **public** URL, not this local HTML preview
- [ ] File size within module limits

## B. Poster (PNG/JPG)

- [ ] File exists: `assets/Multimedia Final Project Poster.jpeg` (PNG/JPG acceptable if specified)
- [ ] Filename matches the brief, including spaces
- [ ] Print or high-res web export (long edge ≥ 1920 px)
- [ ] Headline: Pause. Verify. Report.
- [ ] Audience (Procurement / Finance / Admin) is obvious
- [ ] QR / URL points only at the **public Google Site**
- [ ] No live `http://` IOC links; domains stay defanged with `[.]`
- [ ] No password, OTP, or cloned-login artwork

## C. Radio (MP3/WAV)

- [ ] `media/radio.wav` and/or `media/radio.mp3` present
- [ ] Duration **25–30 seconds**
- [ ] Integrated loudness **−16 LUFS** (see `media/README.md` ffmpeg)
- [ ] True peak ≤ −1.5 dBTP (if measured)
- [ ] Script matches `/docs/project-report.md` §7
- [ ] VO does not read live URLs
- [ ] Plays on a phone and a laptop

## D. Video (MP4)

- [ ] `media/awareness_video.mp4` present
- [ ] Duration **30–60 seconds**
- [ ] **1920×1080**, **H.264** video, AAC audio, `faststart` enabled
- [ ] Captions or on-site transcript available
- [ ] Storyboard shots present: pause → verify callback → report
- [ ] On-screen domains remain defanged
- [ ] No live browse of IOC hosts; no credential UI
- [ ] End card includes campaign line + public Sites URL

## E. Google Sites (public share)

- [ ] Site published
- [ ] Permission: **anyone with the link can view** (or the model required by the lecturer)
- [ ] Same URL used on PDF cover, poster, video end card
- [ ] Poster image visible without login
- [ ] Audio and/or transcript embedded
- [ ] Video embedded and playable without login
- [ ] Audience, checklist, team names, and defanged IOCs present
- [ ] Local `/site-embed/index.html` used only as layout preview — **not** submitted as the live site
- [ ] Incognito / second account test: all media load

## F. Defanging and safety check

Search the PDF, poster, Site, video stills, and this repo for undeffanged hosts.

| Must appear only defanged | Must **not** appear as a live link |
| --- | --- |
| `radiantcomm[.]com` | `radiantcomm.com` |
| `buenavistagardenmaintenancegroup[.]horiznventure[.]cfd` | `buenavistagardenmaintenancegroup.horiznventure.cfd` |
| `donation[.]shiomioshou[.]sa[.]com` | `donation.shiomioshou.sa.com` |

- [ ] No undeffanged IOC in PDF
- [ ] No undeffanged IOC on poster
- [ ] No undeffanged IOC on Google Sites
- [ ] No undeffanged IOC in video frames or captions
- [ ] Repo contains **no** credential-harvesting HTML, obfuscated lure, or C2 script
- [ ] Checklist / Site forms do not POST data anywhere

## G. Pack and hand-in

- [ ] Required files attached or linked as the module specifies
- [ ] Team contributions table matches real work
- [ ] AI usage record filled with actual tools and dates
- [ ] Second teammate completed this checklist independently

**Sign-off**

| Role | Name | Date | Initials |
| --- | --- | --- | --- |
| QA | | | |
| Campaign lead | | | |
