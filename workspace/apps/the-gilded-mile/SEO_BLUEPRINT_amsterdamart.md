# Amsterdam Art — Critical SEO Audit & Action Blueprint
**Site:** https://www.amsterdamart.co/  
**Audit Date:** 2026-02-21  
**Platform:** Shopify  
**Market:** Premium Art Prints, Wall Art — Australia  
**Status:** 🔴 Multiple Critical Issues Found

---

## EXECUTIVE SUMMARY

| Category | Status | Score |
|----------|--------|-------|
| Technical SEO | 🟡 Partial | 6/10 |
| On-Page SEO | 🔴 Critical Issues | 4/10 |
| Page Speed (Mobile) | 🔴 Poor | 42/100 |
| Page Speed (Desktop) | 🟡 Needs Work | 54/100 |
| Schema Markup | 🟡 Partial | 6/10 |
| Image Optimization | 🔴 Critical | 3/10 |
| Content Structure | 🔴 Critical | 3/10 |
| Competitive Position | 🟡 Vulnerable | — |

---

## SECTION 1: CRITICAL ISSUES (Fix First)

### 🔴 CRITICAL #1: Weak Homepage H1
**Current H1:** `Amsterdam Art`  
**Problem:** Only contains brand name. Zero keyword signal.  
**Google sees:** A homepage about "Amsterdam Art" — doesn't know you sell art prints in Australia.  
**Fix:** Change H1 to: `Premium Art Prints & Wall Art | Free Shipping Australia-Wide`

**How to fix in Shopify:** Theme Editor → Homepage section → Edit heading text

---

### 🔴 CRITICAL #2: Dual H1 on Product Pages
**Found on:** `/products/earthy-elegance-2-s` (and likely all product pages)  
**Two H1s detected:**
1. `Earthy Elegance 2` ← correct
2. `Why Buy From Us?` ← WRONG, should be H2

**Problem:** Google penalizes multiple H1s — confuses page topic signal.  
**Fix:** In theme liquid file, change the "Why Buy From Us?" H1 to `<h2>`.

**File to edit:** `sections/product-template.liquid` (or equivalent in your theme)  
Search for: `<h1>Why Buy From Us` → Change to `<h2>Why Buy From Us`

---

### 🔴 CRITICAL #3: No H2 Tags on Homepage
**Current:** H1 → jumps directly to H3s (e.g., "Individually Handcrafted", "Top Collection")  
**Problem:** Missing semantic middle layer. Google can't understand content hierarchy.  
**Fix:** Add H2 wrappers around logical sections:

```
H1: Premium Art Prints & Wall Art | Free Shipping Australia-Wide
  H2: Our Top Collections         ← wrap the collections section
  H2: Why Choose Amsterdam Art    ← wrap the USP section (crafted, shipping etc.)
  H2: Trending in Australia       ← wrap the trending section
```

---

### 🔴 CRITICAL #4: 34 Images Without Alt Text on Homepage
**Found:** 34 images with empty or no alt attribute  
**Problem:** 
- Google Images = completely invisible to you
- Accessibility (WCAG AA) violation
- Missed keyword opportunities

**Fix Pattern:**  
```
❌ <img src="abstract-art.jpg" alt="">
✅ <img src="abstract-art.jpg" alt="Abstract Art Print – Bold Colours for Modern Walls | Amsterdam Art">
```

**Priority order for alt text:**
1. Hero/banner images (biggest keyword impact)
2. Collection thumbnail images
3. Trust badges and icons last

---

### 🔴 CRITICAL #5: Generic Product Image Alt Text
**Current alt text on all product images:** `Amsterdam Art`  
**Problem:** Every product image alt = same keyword → keyword cannibalization, zero specificity  
**Fix Pattern:**
```
❌ alt="Amsterdam Art"  
✅ alt="Earthy Elegance 2 – Abstract Canvas Art Print, 60x90cm | Amsterdam Art"
```

Shopify can automate this via a metafield or via theme liquid:
```liquid
{{ product.title }} - {{ product.type }} | Amsterdam Art
```

---

### 🔴 CRITICAL #6: Typo in Body Copy
**Found:** "We Are An Australian **Businesss**" (3x 's')  
**Problem:** Kills credibility to visitors AND signals low-quality content to Google  
**Fix:** Edit homepage section text → "We Are An Australian Business"

---

### 🔴 CRITICAL #7: Empty "Kitchen" Collection
**URL:** `/collections/kitchen-dinning`  
**Products:** 0  
**Also note:** "dinning" is misspelled (should be "dining")  
**Problem:** 
- Orphaned URL wasting crawl budget
- Google may flag as thin/empty content
- URL slug has a typo

**Fix options:**
1. Delete collection + add 301 redirect from `/collections/kitchen-dinning` → `/collections`
2. OR populate with products immediately

---

## SECTION 2: HIGH PRIORITY ISSUES

### 🟡 HIGH #1: Page Speed — Mobile 42/100
**Metrics:**
| Core Web Vital | Current | Target |
|---------------|---------|--------|
| LCP (Mobile) | 3.0s | < 2.5s |
| CLS (Desktop) | 0.16 | < 0.1 |
| FCP (Mobile) | 1.7s | < 1.8s |

**Root causes & fixes:**
1. **Large images not in WebP format** → Enable WebP in Shopify settings (Online Store → Preferences → Image optimization)
2. **No explicit image dimensions** → Add `width` and `height` attributes to all `<img>` tags → fixes CLS
3. **Lazy loading not applied globally** → Add `loading="lazy"` to all below-fold images
4. **Homepage slider/banner causing CLS** → Add explicit dimensions to banner container CSS

---

### 🟡 HIGH #2: Meta Descriptions Need Improvement

**Homepage (current):**  
`Discover curated art prints and wall decor inspired by European charm, perfect for adding creativity and elegance to your home or office`  
**Problem:** Too generic, no Australia/price/USP mention, won't drive CTR  
**Improved:**  
`Shop 1,600+ premium art prints — handcrafted to order with free shipping across Australia. Abstract, coastal, botanical & more. Easy returns guaranteed.`

**Product pages:**  
Current pattern: `[Product name] – Amsterdam Art`  
This is auto-generated ← add a custom description per product or via SEO template:  
`Buy [Product Name] art print — available in multiple sizes from $X. Handcrafted in Australia with free shipping. Shop Amsterdam Art's exclusive collection.`

---

### 🟡 HIGH #3: Schema Markup Gaps

**What's done ✅:**
- `WebSite` with `SearchAction`
- `ArtStore` with address, phone, hours
- `BreadcrumbList` on collection/product pages
- `ProductGroup` + `Offer` on product pages (price, SKU, availability)

**What's missing ❌:**
1. **`FAQPage` schema** — The collection pages have FAQ sections (confirmed on Abstract Art page) but no FAQ schema. This is a MASSIVE opportunity for Google rich results.
2. **`Review`/`AggregateRating`** — You have Trustpilot reviews (4.5/5, 15 reviews). Add this to Product schema → enables star ratings in search results.
3. **`Organization` schema** on homepage → establishes brand entity in Google Knowledge Graph

**FAQ Schema Template (add to collection pages):**
```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [{
    "@type": "Question",
    "name": "What are the benefits of abstract art?",
    "acceptedAnswer": {
      "@type": "Answer",
      "text": "Abstract art adds colour, energy and conversation to any space..."
    }
  }]
}
```

---

### 🟡 HIGH #4: No H2 Tags — Sitewide Pattern
This isn't just the homepage — the entire site skips H2. Fix at theme level using a batch find-replace in the theme code editor.

---

## SECTION 3: CONTENT & KEYWORD STRATEGY

### Target Keywords (Where You SHOULD Rank)

| Keyword | Volume Est. | Difficulty | Current Gap |
|---------|------------|-----------|-------------|
| art prints australia | High | Medium | Not ranking |
| wall art australia | Very High | High | Not ranking |
| abstract art prints | High | Medium | Potential |
| coastal wall art australia | Medium | Low | Quick win |
| botanical art prints australia | Medium | Low | Quick win |
| buy art prints online australia | Medium | Low | Quick win |
| contemporary wall art | Medium | Medium | Possible |

### vs Key Competitors

| Competitor | Strength | Their Advantage |
|-----------|----------|-----------------|
| Bluethumb.com.au | DA very high | Australian artists, massive volume |
| Urban Road | Brand authority | Premium positioning, Google Shopping |
| Olive et Oriel | DA medium | Strong blog/content strategy |
| Temple & Webster | DA very high | Broad e-comm, huge budget |
| Desenio.com.au | DA medium | Scandinavian niche, Instagram strong |

**Amsterdam Art's Defensible Position:**  
→ "European Artist, Australian Business" — lean into this unique hybrid identity  
→ Make-to-order framing is a differentiator vs mass market → create content around it  
→ Target long-tail: "abstract art prints australia", "coastal art prints free shipping"

---

## SECTION 4: QUICK WIN ACTION LIST (Do First)

| Priority | Action | Time | Impact |
|----------|--------|------|--------|
| 1 | Fix Homepage H1 | 5 min | 🔴 Critical |
| 2 | Fix "Why Buy" H1 → H2 on product template | 10 min | 🔴 Critical |
| 3 | Fix "Businesss" typo | 2 min | Easy |
| 4 | Delete or populate kitchen collection | 5 min | Medium |
| 5 | Enable WebP images in Shopify settings | 2 min | High speed impact |
| 6 | Add alt text to homepage banner images | 30 min | High |
| 7 | Add FAQPage schema to collection pages | 2 hours | High (rich results) |
| 8 | Update product image alts via liquid template | 1 hour | High |
| 9 | Add H2 wrappers to homepage sections | 30 min | Medium |
| 10 | Update homepage meta description | 10 min | Medium CTR |

---

## SECTION 5: LONGER-TERM STRATEGY

### 5.1 — Blog/Content Strategy
None of the competitors mention a blog for Amsterdam Art. This is a HUGE gap.  
**Recommended content pillars:**
- "How to style abstract art in a modern Australian home"
- "Abstract vs Coastal art — which suits your space?"
- "The Amsterdam Art approach: why handcrafted prints differ from mass-market"
- "How to choose art print sizes for different wall spaces" (targets buying intent)

Each article = new keyword entry point + internal links to collection pages

### 5.2 — Google Shopping
No evidence of active Google Shopping campaigns. Product schema is in place (prices, SKU, availability) — connect to Google Merchant Centre for free Shopping listings.

### 5.3 — Image Search Domination
With 1,600+ products, fixing alt text opens up Google Image search as a significant free traffic channel. Art buyers heavily use image search.

### 5.4 — Review Strategy
15 Trustpilot reviews is very low for an art store. Active review solicitation campaign + adding `AggregateRating` to product schema = star ratings in search = higher CTR.

---

## SUMMARY: PRIORITIZED IMPLEMENTATION ORDER

**Week 1 (Critical fixes, no design changes needed):**
1. H1 fixes (homepage + all product pages via template)
2. Typo fixes
3. Alt text on hero images
4. Delete/redirect empty kitchen collection
5. Enable WebP

**Week 2 (Schema + content):**
6. FAQPage schema on all collection pages
7. AggregateRating schema linked to Trustpilot
8. Update all product image alts via liquid template
9. Update homepage meta description
10. Add H2 structure to homepage

**Week 3+ (Growth):**
11. Blog with 4 cornerstone articles (targeting long-tail keywords)
12. Google Merchant Centre setup for Shopping listings
13. Review solicitation campaign (target 50+ Trustpilot reviews)
14. Page speed optimization (image dimensions, lazy load)

---
*Blueprint prepared by: Antigravity AI Assistant*  
*Data sources: Live site audit, Google PageSpeed Insights, competitor analysis*
