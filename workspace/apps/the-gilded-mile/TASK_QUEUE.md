# TASK QUEUE — THE GILDED MILE WORKSPACE
# Updated: 2026-02-21

## ✅ DONE
- [x] Wav2Lip setup and checkpoint download
- [x] LivePortrait animation pipeline
- [x] Shreeya Khanna / Music Dhaara stats pulled (see below)

---

## 🔴 ACTIVE: Video Quality Fix
**Problem:** Output video blurry due to oversized Wav2Lip face box + no post-enhancement
**Fix Plan:**
1. Re-run Wav2Lip with tight face-only box (face is ~100-420x, 30-380y in 524x526 frame)
2. Apply GFPGAN face restoration pass post-Wav2Lip
3. Validate output before delivery (sharpness score, face detection, motion check)

---

## 📋 PENDING TASK 1: SEO Analysis — amsterdamart.co
**Site:** https://www.amsterdamart.co/
**Scope:** Critical SEO audit using available tools (crawl, meta, structure, speed, schema)
**Key findings so far (from page scrape):**
- Shopify-based Australian art print store
- Typo in body: "Australian Businesss" (3x s) — credibility issue
- Missing H1/H2 hierarchy (multiple H3 used as content headers)
- "kitchen" collection has 0 products — orphaned URL, waste of crawl budget
- OG description is generic ("Discover curated art prints...")
- No structured data schema visible (Product, BreadcrumbList, Organization)
- Page title: "Premium Art Prints & Wall Art for Stylish Spaces | Amsterdam Art" — reasonable
- Category URLs are clean (/collections/abstract-art etc.)

**TODO:**
- Full technical audit (page speed, Core Web Vitals, mobile viewport)
- Backlink profile check
- Schema markup analysis
- Keyword gap analysis vs competitors

---

## 📋 PENDING TASK 2: Shreeya Khanna / Music Dhaara — Stats Report
**As of 2026-02-21:**

### YouTube
| Metric | Value |
|--------|-------|
| Channel | Music Dhara |
| Handle | @MusicDharashreeyakhanna |
| Subscribers | **1,230** |
| Total Views | **59,877** |
| Video Count | 66 videos |
| Joined | January 13, 2019 |
| Best Video | ~1,000 views ("Satnam Waheguru") |
| Recent Avg | 60-150 views/video |
| Latest Video | "Kuch Kuch Hota Hai Cover" — 64 views |

### Instagram
| Metric | Music.Dhara | Personal |
|--------|-------------|---------|
| Handle | @music.dhara | @shreeyakhanna4 |
| Followers | **213** | **136** |
| Following | 60 | — |
| Posts | 58 | 34 |
| Bio | "Singer | Performer ✨ Blending classical roots with modern vibes" | — |

### Spotify
| Metric | Value |
|--------|-------|
| Monthly Listeners | **17** |
| Top Track | "Safar" |
| Also Released | "Bin Tere Koi Khalish Hai", "Maha Mrityunjaya Mantra" |

### Summary Assessment
- Early growth stage, consistent output (66 videos over 7 years)
- Strong niche: Indian classical + Bollywood covers
- Biggest gap: Social media engagement is very low for the content volume
- Opportunity: Reels/Shorts strategy for the covers content could 10x reach quickly

---

## 📋 PENDING TASK 3: HP Jet Fusion 4200 — Older Firmware
**Status:** HP only publicly hosts latest firmware (TATDAG_20_21_26.12, Aug 2023, 1.7GB)
**Direct download (latest):** https://ftp.hp.com/pub/softlib/software13/printers/3D/TATDAG_20_21_26.12.fmw
**Older versions:** NOT publicly available — HP removed them
**Options to get older version:**
1. Contact HP 3D Support directly: 1-800-474-6836 (US) or your regional HP 3D printing support
2. Check with your HP authorized service partner/reseller
3. Check if your organization's IT admin has it backed up anywhere else (email archives, old backup drives)
4. The Wayback Machine has snapshots of the HP drivers page from 2020-2021 but the FTP links from that era return 404 — files have been deleted from HP servers
