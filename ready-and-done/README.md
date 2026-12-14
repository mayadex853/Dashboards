# Ready and Done: marketing + SEO site

Static site (Astro) for the **Ready and Done** Etsy shop. No cart, no checkout. It ranks for household-organization
keywords, sends visitors to the Etsy listings, and collects emails.

```bash
npm install          # once
npm run dev          # local site at http://localhost:4321 (auto-reloads)
npm run build        # production build into dist/
npm run preview      # serve the built site locally
```

## Where things live

| What | Where |
|---|---|
| Blog posts (markdown) | `src/content/blog/*.md` |
| Products (the Etsy listings) | `src/data/products.json` |
| Product thumbnails | `src/assets/products/<slug>.jpg` |
| Site name, Etsy URL, contact email, email-form settings | `src/config.ts` |
| Product categories / groups | `src/lib/categories.ts` |
| Pages | `src/pages/` |
| Colors / styling | `src/styles/global.css` (variables at the top) |

## Add a blog post (no code)

1. Create a file in `src/content/blog/`, e.g. `budget-tracker-printable-for-families.md`. The **filename becomes the URL**
   (`/blog/budget-tracker-printable-for-families/`).
2. Start it with this header (called frontmatter), then write in normal markdown:

```md
---
title: "Budget Tracker Printable for Families: Where to Start"   # becomes the H1
metaTitle: "Budget Tracker Printable for Families (Simple Start)"  # Google title, keep under 60 characters
description: "One or two sentences, 155 characters max, with the main keyword."
pubDate: 2026-12-20
keyword: "budget tracker printable"
products:                       # slugs from products.json. First one = hero image + "Shop on Etsy" cards
  - paycheck-budget-planner
heroAlt: "Paycheck Budget Planner printable guide"
---

Intro paragraph with the keyword in the first 100 words.

## Use H2s for each section

Link to products with an internal link: [Paycheck Budget Planner](/shop/#paycheck-budget-planner)
and to other posts: [home binder guide](/blog/home-management-binder-setup/).
```

3. Save. The post appears on `/blog/`, the homepage (3 newest), and in `sitemap.xml` automatically. Set `draft: true`
   in the header to hide a post while you work on it.

**SEO habits baked in:** one H1 (the title), H2/H3 for structure, product links to `/shop/#slug`, and an outbound
"Shop on Etsy" card section under every post. Aim for 800+ words, include the keyword in the title, first paragraph and
one H2, and link to 2 to 3 other pages on the site.

## Add or update products

**Easiest: re-import from Etsy.** In Etsy Shop Manager, go to Settings, Options, Download Data, then choose
"Currently for sale listings" and download the CSV. Then:

```bash
npm run import-etsy -- path/to/EtsyListingsDownload.csv
```

This adds new listings, downloads and resizes their images, and updates prices. **Anything you've edited by hand
(blurb, url, category, group, featured) is kept.** Listings you've removed from Etsy are dropped from the file.
Review new entries in `products.json`: write a short `blurb`, check the `category`/`group`, and add the `url`.

**Or by hand:** copy an existing object in `src/data/products.json` and edit it. Put a square-ish image at
`src/assets/products/<slug>.jpg`.

Product fields: `slug` (unique, lowercase-hyphens), `title` (short display name), `fullTitle` (Etsy title),
`price`, `blurb` (1 to 2 sentence pitch), `category` (`life-admin`, `kids` or `new-parents`), `group` (sub-heading
within the category), `featured` (`true` shows it on the homepage), `image`, `url`.

### Listing URLs

Each product's `url` is its direct Etsy listing link (`https://www.etsy.com/listing/<id>`). Etsy's CSV export
doesn't include listing IDs, so for **new** products paste the URL from the listing page into `"url"`. If `url` is
left empty, the button falls back to a search inside the shop.

## Email signup

The signup forms post to **Kit** (form ID 10328194, set in `src/config.ts`). In Kit, the form's Settings, General
tab should be set to "Redirect to an external page" with `https://readyanddone.co/thanks/`. To switch providers or
forms:

1. Create a form at your provider (Kit, Mailchimp, Buttondown, etc.) and find its **form action URL** (in the
   provider's "embed / HTML form" option).
2. In `src/config.ts`, set `emailForm.action` to that URL and `emailField` to the name of the email input in the
   provider's HTML (Kit: `email_address`, Mailchimp: `EMAIL`, Buttondown: `email`). Add any required hidden fields
   under `extraFields`.
3. Rebuild/redeploy. The same form is used on every page.

## SEO checklist (already done)

Unique `<title>` and meta description per page, canonical URLs, OpenGraph and Twitter tags, a default share image
(`public/og-default.png`, regenerate with `node scripts/make-og.mjs`), `sitemap-index.xml` (auto-generated),
`robots.txt`, JSON-LD (Organization, WebSite, BlogPosting, Breadcrumb, product ItemList), WebP images with alt text,
semantic HTML, and no client-side JavaScript beyond the signup form.

After launch: add the site in **Google Search Console** (verify the domain via DNS), submit
`https://readyanddone.co/sitemap-index.xml`, and request indexing for the homepage and each blog post.

## Deploy and domain

Hosted on Vercel (project `ready-and-done`, root directory `ready-and-done`, framework Astro). Every push to `main`
deploys automatically.

### GoDaddy DNS records for readyanddone.co

In GoDaddy: My Products, the domain, **DNS**. Leave nameservers and any MX/TXT (email) records alone.

| Type | Name | Value | TTL |
|---|---|---|---|
| A | `@` | `216.198.79.1` | 600 |
| A | `@` | `64.29.17.1` | 600 |
| CNAME | `www` | `691826bdceb8c28c.vercel-dns-017.com` | 1 hour |

Delete or edit the existing `A @ "Parked"` record and the existing `CNAME www` (currently pointing at `@`) so
there is only one record per name. `www.readyanddone.co` redirects to `readyanddone.co`. Vercel issues the HTTPS
certificate automatically once DNS resolves (minutes to an hour or two).

## Free printables (lead magnets)

Each freebie lives in `src/data/freebies.json` (title, intro, linked paid product, Kit form `action`) with its cover image at `src/assets/freebies/<slug>.webp`. Pages are generated automatically at `/free/<slug>/`.

- To go live, paste each freebie's Kit form action URL (`https://app.kit.com/forms/<id>/subscriptions`) into its `action` field.
- To show a freebie box under a blog post, add `freebie: <slug>` to the post's front matter. Posts without it show the general signup box.
- The homepage and Contact page keep the general signup box.
