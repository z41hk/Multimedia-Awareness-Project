# BAXU1133 Cybersecurity Awareness Campaign

**Phishing Awareness for Corporate Procurement, Finance, and Administration**

---

## Cover Page

| Field | Detail |
| --- | --- |
| Course | BAXU1133 Cybersecurity Awareness |
| Assignment | Multimedia Final Project — Phishing Awareness Campaign |
| Campaign title | Pause. Verify. Report. |
| Selected audience | Corporate Procurement / Finance / Admin staff |
| Submission format | Written report, poster, radio spot, video, Google Sites page |
| Google Sites URL | `https://sites.google.com/view/REPLACE-WITH-PUBLIC-SITE` |
| Team | Replace with official student names and IDs |
| Institution | Replace with university / faculty / programme |
| Date | Replace with submission date |
| Declaration | This submission is an awareness campaign only. No live lures, credential forms, or command-and-control material are included. |

**Pause. Verify. Report.**

A workplace campaign that helps procurement, finance, and administration staff recognise vendor-payment and invoice-themed phishing before money or credentials leave the organisation.

---

## 1. User Segments

The campaign begins with three overlapping workplace groups that routinely handle money, vendors, and documents. Each group sees different message types, but all three can approve a payment, open an attachment, or forward a request under time pressure.

### 1.1 Segment map

| Segment | Typical roles | High-value actions | Common inbound messages | Primary risk if deceived |
| --- | --- | --- | --- | --- |
| Corporate Procurement | Buyers, sourcing specialists, vendor onboarding officers, category managers | Approve suppliers, change bank details, sign purchase orders | RFQs, vendor onboarding packs, “updated banking details”, catalogue or portal invitations | Supplier-bank-detail fraud; purchase-order redirection |
| Finance | Accounts payable, treasury, payroll, controllers, invoice processors | Release payments, validate invoices, update beneficiary records | Invoices, payment chasers, ERP alerts, tax or audit notices | Fraudulent wire / ACH / GIRO release; invoice substitution |
| Administration | Executive assistants, office managers, facilities coordinators, reception | Book services, process reimbursements, circulate “urgent” requests from seniors | Facilities quotes, donation / CSR asks, calendar or DocuSign-style requests | Lookalike service invoices; authority-spoofed payment requests |

### 1.2 Shared workplace conditions

These segments share conditions that phishing operators exploit:

- High email volume and frequent attachments (PDF invoices, Excel payment schedules, scanned quotes).
- Time pressure around month-end, vendor cut-off, and audit cycles.
- Legitimate use of external senders (suppliers, contractors, banks, NGOs, facilities firms).
- Frequent last-minute “please process today” language from real managers.
- Mixed channels: email, WhatsApp/Teams forwards, shared mailboxes, and scanned paperwork.

### 1.3 Why one campaign can serve all three

A single campaign works if it trains a shared behaviour rather than a single job title:

1. **Pause** when money, bank details, passwords, or “urgent exceptions” appear.
2. **Verify** using a known contact path, not the details inside the message.
3. **Report** suspicious messages to the SOC / IT security mailbox instead of deleting them quietly.

---

## 2. Selected Audience

**Primary audience:** Corporate Procurement, Finance, and Administration staff in a mid-to-large organisation who can influence or complete vendor payments.

**Why this audience was selected**

- They sit on the payment path. A single successful message can move funds without malware.
- Their legitimate work already looks like phishing: invoices, onboarding links, facilities quotes, and donation requests.
- Shared mailboxes and delegated approvals make “the boss asked me to pay this” a credible story.
- Training that only talks about personal email or social media will miss their actual daily risk.

**In-scope workplaces:** headquarters finance floors, procurement shared services, campus / facilities admin offices, and regional AP teams.

**Out of scope for this campaign:** consumer retail shoppers, students’ personal inboxes, and red-team / offensive simulation design. This project is awareness and reporting behaviour, not an attack kit.

**Success looks like**

- Staff can name three warning signs in a vendor or invoice email.
- Staff know they must not use contact details or links supplied in a suspicious message.
- Staff know how to report to the SOC and what information to include.
- Staff treat “urgent payment + new bank details + do not call the usual vendor” as a stop condition.

---

## 3. Persona

### 3.1 Persona card — Aisha Rahman, Senior Procurement Executive

| Field | Detail |
| --- | --- |
| Name | Aisha Rahman |
| Role | Senior Procurement Executive, Corporate Sourcing |
| Age band | Early 30s |
| Work setting | Open-plan office; hybrid two days at home |
| Tools | Outlook, Teams, SAP / Oracle AP inbox, shared `procurement@` mailbox, vendor portals |
| Typical day | RFQs, vendor onboarding, purchase-order chasing, last-minute facilities and professional-service quotes |
| Motivations | Close POs before cut-off; keep suppliers paid; avoid being the person who delayed a project |
| Pressures | Month-end; “the MD already agreed”; vendors chasing overdue invoices; audit samples |
| Digital habits | Opens attachments on laptop; sometimes forwards WhatsApp screenshots from suppliers; uses phone for OTP |
| Security habits | Completed annual e-learning; knows not to share passwords; still trusts official-looking letterheads |
| Blind spots | Assumes a known vendor name in the subject line is enough; rarely checks the actual sending domain; treats facilities / CSR messages as “admin, not finance fraud” |
| Quote | “If it looks like the usual invoice pack, I process it. We do not have time to call every supplier.” |

### 3.2 A day in Aisha’s inbox

1. Morning: 40+ emails in the shared procurement mailbox, including three PDF invoices and one “updated company letterhead”.
2. Midday: a facilities coordinator asks her to “just approve this garden maintenance renewal so Finance can pay today”.
3. Afternoon: a message using a lookalike vendor name asks staff to “confirm the donation receipt portal” for a CSR event.
4. Late day: a supplier claims their previous bank account was frozen and attaches a form.

Aisha is competent and busy. The campaign must fit into 30 seconds of radio, one poster glance, and a one-minute video — not another long policy PDF.

### 3.3 Design implications from the persona

| Persona insight | Campaign choice |
| --- | --- |
| She trusts familiar vendor names | Show lookalike domains, not only “unknown sender” advice |
| She is punished for delay more than for extra verification | Make verification a 60-second callback, not a bureaucracy |
| She handles facilities and CSR mail, not only purchase orders | Use invoice, maintenance, and donation examples together |
| She will not remember ten red flags | Teach three behaviours: Pause / Verify / Report |
| She needs a clean reporting path | End every asset with the SOC reporting action |

---

## 4. SOC-derived Threat Analysis

This section is written from a **defensive / awareness** viewpoint. Indicators are **defanged** so they cannot be used as live clickable lures. Square brackets break the domain. Do not undeffang these indicators in posters, video, radio, or the Google Site.

### 4.1 Defanged indicators of compromise (IOCs)

| Type | Defanged indicator | Awareness reading |
| --- | --- | --- |
| Domain | `radiantcomm[.]com` | Lookalike / unrelated “communications” branding that can be dressed up as a vendor or billing portal |
| Domain | `buenavistagardenmaintenancegroup[.]horiznventure[.]cfd` | Long, professional-sounding facilities vendor name on an unusual suffix and nested host |
| Domain | `donation[.]shiomioshou[.]sa[.]com` | Donation / CSR-themed host that can ride on charity or event language |

**Handling rule for the whole submission:** keep the square-bracket defanging in every public artefact. Do not register, visit, or reproduce these hosts as live links.

### 4.2 What a SOC would typically flag

Without reproducing any lure kit, a SOC narrative for this audience looks like:

1. **Vendor and facilities impersonation.** Messages borrow the look of invoices, maintenance renewals, or onboarding packs. The display name may match a real supplier while the sending domain does not.
2. **Payment-path social engineering.** The ask is not “open this malware”. The ask is “update the beneficiary”, “pay this overdue invoice”, or “use this portal to confirm the transfer”.
3. **CSR / donation cover.** Charity language lowers suspicion among admin and finance staff who already process legitimate donations and event payments.
4. **Unusual domain structure.** Nested hosts, uncommon public suffixes (for example `.cfd`), and words stuffed into a long vendor-like hostname are reporting signals even when the logo looks right.
5. **Callback interference.** The message supplies a new phone number, a new finance contact, or a “do not use previous details” instruction so the victim never reaches the real vendor.

### 4.3 Mapping IOCs to audience moments

| Defanged IOC | Likely story staff might believe | Who is most exposed | Pause trigger to teach |
| --- | --- | --- | --- |
| `radiantcomm[.]com` | “Billing portal / communications vendor needs a login or invoice download” | Procurement + Finance | Unknown portal + payment or login ask |
| `buenavistagardenmaintenancegroup[.]horiznventure[.]cfd` | “Facilities contractor sending a renewal, site visit, or outstanding invoice” | Admin + Procurement | Long vendor-like host, odd suffix, urgent site-service invoice |
| `donation[.]shiomioshou[.]sa[.]com` | “CSR / donation receipt, pledge form, or event payment page” | Admin + Finance | Donation language plus a domain the organisation did not publish |

### 4.4 Impact if staff do not pause

| Impact | Description |
| --- | --- |
| Direct financial loss | Funds released to an attacker-controlled account after a fake invoice or bank-detail change |
| Process compromise | Vendor master data changed, so later genuine invoices also pay the wrong account |
| Credential risk | Staff enter SSO or portal passwords on a lookalike page (this campaign never demonstrates such a page) |
| Operational delay | Genuine suppliers go unpaid while the organisation investigates |
| Trust damage | Internal blame between Procurement, Finance, and Admin after a preventable payment |

### 4.5 Defensive behaviours this campaign trains

1. Read the **actual sending domain**, not the display name or logo.
2. Treat **new bank details, new portals, and donation payment links** as high risk until verified out-of-band.
3. Call the vendor or facilities contractor on a number from the **approved vendor record / last paid invoice**, never from the email.
4. Do not use a QR code, shortened link, or “view invoice” button as the verification method.
5. Send the original message (headers if possible) to the SOC. Do not forward it to more colleagues “for a second opinion” as a substitute for reporting.

### 4.6 What this report deliberately does not include

- No full email lures, HTML kits, landing pages, or password fields.
- No live URLs, IP addresses, or undeffanged hosts.
- No malware hashes, exploit steps, or command-and-control replay.
- No instructions that would help someone run the same campaign against a victim.

The IOCs exist only so students can show they read a SOC-style brief and translated it into staff-facing advice.

---

## 5. Campaign Concept

### 5.1 Campaign name and line

**Name:** Pause. Verify. Report.

**Line:** If it asks for money, bank details, or a login, do not use the contacts in the message.

### 5.2 Big idea

Staff already know “phishing exists”. They do not always recognise it when it wears a vendor invoice, a garden-maintenance renewal, or a donation receipt. The campaign uses three concrete workplace stories and one repeatable action.

### 5.3 Creative platform

| Element | Choice |
| --- | --- |
| Tone | Calm, adult, operational — not cartoonish “don’t get hooked” humour |
| Palette | Navy (`#0B1F3A`) and amber (`#E0A106`) for authority + alert |
| Hero visual | A staff member hovering over an invoice email, then picking up a known-number call |
| Motif | A pause bar / stop-stripe before the pay button |
| Channel mix | A3/A2 poster, 25–30 s radio, 30–60 s video, Google Sites hub |
| Call to action | Report to SOC / IT Security using the organisation’s existing mailbox or button |

### 5.4 Three proof points (used across all assets)

1. **Display names lie.** The logo can be copied; the domain is harder to fake well.
2. **Urgent payment is a procedure, not a favour.** Real vendors can wait for a callback.
3. **Reporting protects the next person.** Deleting quietly leaves the same lure in a shared mailbox.

### 5.5 Message architecture

| Layer | Content |
| --- | --- |
| Hook | “The invoice looks real. The domain may not be.” |
| Problem | Procurement, Finance, and Admin are paid to move quickly on vendor mail. |
| Evidence | Three defanged examples: comms portal, facilities contractor, donation host. |
| Action | Pause. Verify with a known number. Report to the SOC. |
| Reward | You keep the payment run clean and you are not blamed for “slowing things down” — verification is the job. |

### 5.6 Channel roles

| Asset | Job | Length / size |
| --- | --- | --- |
| Poster | Stop people at lifts, AP benches, and pantry noticeboards | One glance + QR to the Site |
| Radio | Catch people during commute / internal radio / hold music | 25–30 seconds |
| Video | Show the callback behaviour, not the lure | 30–60 seconds |
| Google Sites | Hold transcript, checklist, team credits, and file downloads | Public view link |

---

## 6. Poster Notes

**Working file to place:** `assets/Multimedia Final Project Poster.jpeg`

### 6.1 Layout

| Zone | Content |
| --- | --- |
| Top bar | Course code BAXU1133 · navy field · small amber rule |
| Headline | PAUSE. VERIFY. REPORT. |
| Subhead | Vendor invoices, facilities renewals, and donation requests can be phishing. |
| Visual | Split frame: (left) blurred invoice on screen with no readable live URL; (right) staff member calling from the vendor master record |
| Three columns | 1) Check the real domain 2) Call a number you already have 3) Send it to the SOC |
| IOC strip | Defanged only: `radiantcomm[.]com` · `buenavistagardenmaintenancegroup[.]horiznventure[.]cfd` · `donation[.]shiomioshou[.]sa[.]com` |
| Footer | Google Sites QR · SOC reporting line placeholder · team names |

### 6.2 Copy deck (poster-ready)

**Headline:** Pause. Verify. Report.

**Support:** If an email changes bank details, pushes a new portal, or asks you to “pay today”, stop. Logos are easy. Callbacks are harder for criminals.

**Column 1 — Pause:** New beneficiary. Odd domain. Donation or facilities invoice you were not expecting.

**Column 2 — Verify:** Use the phone number from last month’s paid invoice or the approved vendor record. Do not call the number in the email.

**Column 3 — Report:** Forward the original message to IT Security / SOC. Do not test the link “just to see”.

**Disclaimer line:** Indicators are defanged for awareness. Do not visit these hosts.

### 6.3 Production notes

- Export print PDF and a web JPEG/PNG (long edge ≥ 1920 px for the Site).
- Keep body text ≥ 18 pt for A2 viewing distance.
- Do not typeset live `http://` links for the IOCs.
- Do not show a filled password box, OTP field, or realistic cloned login page.
- Alt-text for the Site: “Poster for Pause Verify Report phishing awareness campaign aimed at procurement, finance, and admin staff.”

---

## 7. Radio Script (25–30 seconds)

**Title:** Pause. Verify. Report.  
**Length target:** 28 seconds at a measured spoken pace (~70–75 words).  
**VO:** One speaker, calm, no alarmist music sting under the words. Low navy-and-amber ident at the tail only.

### 7.1 Script (read as-is)

**SFX:** Short two-beat pause tone.

**VO:**  
If an invoice, vendor update, or donation request asks you to pay, click, or change bank details — pause. Check the real sending domain. Call the supplier on a number you already have, not the one in the email. Then report it to Security. Procurement, Finance, Admin: pause, verify, report.

**SFX:** Ident. **Tag:** BAXU1133 Cybersecurity Awareness.

### 7.2 Word count and timing

| Item | Count |
| --- | --- |
| Spoken words (VO only) | 62 |
| Estimated duration at 130 wpm | ~28 s |
| Estimated duration at 120 wpm | ~31 s (trim ident if needed) |

**Trim option (if over 30 s):** drop “Procurement, Finance, Admin:” and keep the last four words.

### 7.3 Production notes

- Record dry, then normalise to **−16 LUFS** (see `/media/README.md`).
- No background dialogue that recites live URLs.
- Do not spell out undeffanged domains on air. If domains are mentioned at all, keep them defanged in any on-screen companion text, not as a readable live address.

---

## 8. Video Storyboard (30–60 seconds)

**Working title:** The Invoice Can Wait  
**Duration:** 45 seconds preferred (legal range 30–60).  
**Aspect:** 1920×1080, 25 or 30 fps, H.264.  
**On-screen rule:** any domain text must stay defanged. No live browser demo of the IOC hosts.

### 8.1 Storyboard

| Time | Shot | Visual | On-screen text | Audio |
| --- | --- | --- | --- | --- |
| 0–4 s | 1. Open | Wide, finance/procurement desk. Monitor glow. A notification lands. | PAUSE. VERIFY. REPORT. | Soft room tone. Pause-tone SFX. |
| 4–12 s | 2. Temptation | Over-shoulder, email list. Subject lines suggest invoice / facilities / donation. Sender domain is shown only as defanged text overlay, never as a live address bar. | “Urgent invoice” is not a procedure. | VO: “It looks like a normal vendor email.” |
| 12–20 s | 3. The tell | Cut-in: display name looks familiar; domain overlay shows one defanged IOC. Hands hover on the mouse, then lift. | Check the domain, not the logo. | VO: “Logos are easy to copy. Domains are a warning.” |
| 20–32 s | 4. Verify | Staff member opens the approved vendor record / last paid invoice and dials that number. Second person (or phone VO) confirms they did not send a portal or new bank form. | Call a number you already trust. | VO: “Call the number you already have — not the one in the email.” |
| 32–40 s | 5. Report | Forward / “Report phishing” action to SOC. No password fields. Checklist ticks on screen. | Send the original email to Security. | VO: “Then report it. You are protecting the next payment run.” |
| 40–45 s | 6. End card | Navy field, amber rule, poster still, QR to Google Sites, team credit. | Pause. Verify. Report. · BAXU1133 | Radio tag / ident. |

### 8.2 Shot list (production)

1. Desk establishing shot (no readable personal data on screen).
2. Insert of defanged domain as a graphic card, not a live website.
3. Hand lifting off mouse (the “pause”).
4. Vendor master record with a dummy company name, not a real supplier’s confidential data.
5. Phone callback.
6. SOC report action.
7. End card with public Google Sites URL.

### 8.3 Accessibility

- Burn in or subtitle the VO.
- Do not rely on colour alone for the three steps; number them 1 / 2 / 3.
- End card contrast: amber on navy, large type.

---

## 9. AI Usage Record

This table records AI assistance used to prepare the submission workspace and drafting support. Replace tool names, dates, and prompts with the team’s actual log before submission.

| Date | Tool | Task | Prompt / instruction (summary) | Human review and changes |
| --- | --- | --- | --- | --- |
| YYYY-MM-DD | AI coding assistant | Create project folders, report outline, PDF build script, Site preview, QA checklist | Build an awareness-only BAXU1133 workspace with defanged IOCs and no lure pages | Team must replace cover details, record real contributions, insert the public Google Sites URL, and fact-check all copy |
| YYYY-MM-DD | (optional) Image model | Poster layout exploration | Navy/amber awareness poster, no live URLs, no login form | Designer redraws in the required tool; no cloned brand login |
| YYYY-MM-DD | (optional) Speech / edit assist | Radio timing and VO tightening | Shorten script to 25–30 s | Final VO recorded by a team member |
| YYYY-MM-DD | (optional) Caption assist | Video subtitle draft | Transcribe VO | Team checks names, IOCs remain defanged |

**AI use principles for this module**

- AI may help with structure, plain-language editing, and layout code.
- AI must not be used to generate credential-harvesting pages, obfuscated lures, exploit code, or live C2.
- All academic claims, persona details, and team credits are the students’ responsibility.
- Defanged IOCs stay defanged in every AI-assisted rewrite.

---

## 10. Team Contributions

Replace placeholder names with the official roster. Percentages should sum to 100.

| Name | Student ID | Role | Primary deliverables | Approx. contribution |
| --- | --- | --- | --- | --- |
| Member A | | Campaign lead / copy | Concept, persona, radio script, report narrative | % |
| Member B | | Design | Poster, visual system, storyboard frames | % |
| Member C | | Motion / AV | Video edit, radio record, loudness and 1080p export | % |
| Member D | | Web / QA | Google Sites page, preview HTML checks, QA checklist sign-off | % |

**Shared responsibilities:** threat-analysis wording, defanging check, public link permissions, final PDF export.

**Individual reflection (optional short statements):** each member adds two sentences on what they produced and what they would improve after submission.

---

## 11. Google Sites URL

**Public view URL (required):**

`https://sites.google.com/view/REPLACE-WITH-PUBLIC-SITE`

**Before locking the report**

1. Set the Site to **anyone with the link can view** (or the permission model required by the module).
2. Paste the same URL on the poster QR, video end card, and this cover page.
3. Confirm the Site contains: poster image, radio player or transcript, video, checklist, team names, and defanged IOCs only.
4. Use `/site-embed/index.html` only as a **local layout preview**. It is not the submission URL.

---

## Appendix A — Audience checklist (also used on the Site)

Before you pay, click, or update a vendor record:

1. Does this message change **bank details**, ask for a **login**, or demand **payment today**?
2. Does the **sending domain** match the supplier you already pay?
3. Can you reach them on a number from the **last genuine invoice or vendor master**, not from this email?
4. Is a **donation, facilities, or CSR** request arriving from a host your organisation never published?
5. If anything is off: **do not click**. **Report** the original message to the SOC.

## Appendix B — Defanging reminder

| Written in this project | Never write in public artefacts |
| --- | --- |
| `radiantcomm[.]com` | `radiantcomm.com` as a live link |
| `buenavistagardenmaintenancegroup[.]horiznventure[.]cfd` | clickable nested host |
| `donation[.]shiomioshou[.]sa[.]com` | live donation URL |

## Appendix C — File map for submission

| File | Location after production |
| --- | --- |
| Written report PDF | `dist/BAXU1133_Phishing_Awareness_Report.pdf` |
| Poster | `assets/Multimedia Final Project Poster.jpeg` |
| Radio | `media/radio.wav` and/or `media/radio.mp3` |
| Video | `media/awareness_video.mp4` |
| QA | `QA_CHECKLIST.md` |
