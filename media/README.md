# Media production checklist

Place finished AV files in this folder. Place the poster in `/assets/`. This campaign is **awareness only**: no live lure screens, no credential fields, no undeffanged IOC links.

## Files to deliver

| Asset | Put it here | Spec |
| --- | --- | --- |
| Poster | `/assets/Multimedia Final Project Poster.jpeg` | JPEG or PNG also acceptable if the module allows; long edge ≥ 1920 px |
| Radio | `/media/radio.wav` and/or `/media/radio.mp3` | 25–30 s · stereo or mono · normalised to **−16 LUFS** |
| Video | `/media/awareness_video.mp4` | 30–60 s · **1080p H.264** · AAC audio · `+faststart` |

Optional working names after ffmpeg:

- `radio_norm.wav` / `radio_norm.mp3`
- `awareness_video_1080p.mp4`

When a file is final, rename (or copy) it to the delivery names above.

## Poster

1. Source file: `C:\Users\User\Downloads\Multimedia Final Project Poster.jpeg`
2. Copy it to `baxu1133-phishing-campaign/assets/Multimedia Final Project Poster.jpeg` (run `scripts/copy_poster.ps1` in a normal PowerShell window if the IDE sandbox blocks the copy).
3. Confirm:

   - Headline reads **Pause. Verify. Report.**
   - IOCs stay defanged: `radiantcomm[.]com`, `buenavistagardenmaintenancegroup[.]horiznventure[.]cfd`, `donation[.]shiomioshou[.]sa[.]com`
   - No QR/URL points at those hosts
   - Google Sites public URL (or placeholder replaced) is the only campaign link
   - No password box, OTP field, or cloned login page

## Radio — loudness −16 LUFS

Install [ffmpeg](https://ffmpeg.org/) so `ffmpeg` is on `PATH`.

Inspect the source:

```powershell
ffmpeg -i ".\radio.wav"
```

### One-pass loudnorm (usually enough for a 30 s VO)

WAV:

```powershell
ffmpeg -y -i ".\radio.wav" -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -c:a pcm_s16le ".\radio_norm.wav"
```

MP3:

```powershell
ffmpeg -y -i ".\radio.wav" -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -c:a libmp3lame -b:a 192k ".\radio_norm.mp3"
```

If the source is already MP3:

```powershell
ffmpeg -y -i ".\radio.mp3" -af "loudnorm=I=-16:TP=-1.5:LRA=11" -ar 48000 -c:a libmp3lame -b:a 192k ".\radio_norm.mp3"
```

### Two-pass loudnorm (more accurate integrated loudness)

Pass 1 prints measured values:

```powershell
ffmpeg -i ".\radio.wav" -af "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json" -f null -
```

Pass 2 — paste the measured values from pass 1:

```powershell
ffmpeg -y -i ".\radio.wav" -af "loudnorm=I=-16:TP=-1.5:LRA=11:measured_I=-19.2:measured_TP=-2.1:measured_LRA=6.5:measured_thresh=-29.8:offset=0.4" -ar 48000 -c:a pcm_s16le ".\radio_norm.wav"
```

Replace the `measured_*` numbers with the JSON from pass 1. Target: **I = −16 LUFS**, true peak ≤ **−1.5 dBTP**.

Copy the approved file to `radio.wav` and/or `radio.mp3` in this folder.

## Video — 1080p H.264

```powershell
ffmpeg -i ".\awareness_video.mp4"
```

Normalise picture to 1920×1080 (letterbox if needed), H.264 + AAC, web-optimised:

```powershell
ffmpeg -y -i ".\awareness_video.mp4" -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,format=yuv420p" -r 30 -c:v libx264 -profile:v high -level 4.1 -preset medium -crf 20 -c:a aac -b:a 192k -ac 2 -ar 48000 -movflags +faststart ".\awareness_video_1080p.mp4"
```

If audio also needs broadcast-style loudness:

```powershell
ffmpeg -y -i ".\awareness_video.mp4" -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,format=yuv420p" -af "loudnorm=I=-16:TP=-1.5:LRA=11" -r 30 -c:v libx264 -profile:v high -preset medium -crf 20 -c:a aac -b:a 192k -ac 2 -ar 48000 -movflags +faststart ".\awareness_video_1080p.mp4"
```

Copy the approved file to `awareness_video.mp4`.

### Video content checks (not just codecs)

- Duration 30–60 seconds
- Any on-screen domain uses square-bracket defanging
- No live browser visit to campaign IOCs
- No credential-harvest UI
- Burned-in captions or a sidecar transcript on the Google Site
- End card: Pause. Verify. Report. + public Google Sites URL

## After export

1. Play radio and video on laptop speakers and phone.
2. Confirm poster filename spelling, including spaces: `Multimedia Final Project Poster.jpeg`.
3. Tick the matching rows in `/QA_CHECKLIST.md`.
4. Upload the same files to the public Google Site (view permission on).
