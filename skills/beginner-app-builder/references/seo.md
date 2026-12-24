# SEO to Google Standards

This checklist follows Google's own Search Essentials and Search Central documentation, the same sources the seo skill is built on. Google rewards pages that are crawlable, fast, clearly written for people, and honest about what they are. Finish this list before calling an app launched.

## Make every page findable and readable by Google

- Render the important content on the server with Next.js, so the words and links are in the HTML Google receives rather than appearing only after scripts run in the browser.

- Give every page a unique title that says what the page is and a unique meta description that earns the click, using the Next.js metadata export rather than hand written tags repeated across pages.

- Use one clear heading at the top of each page and order the rest in a sensible outline, with real text for anything that matters and descriptive words in links instead of click here.

- Set the canonical address on pages that can be reached at more than one URL, so Google credits one version instead of splitting the page against itself.

- Add descriptive alt text to images that carry meaning, compress images, and serve them through the Next.js image component so pages stay fast.

## Give Google the two map files

- Generate sitemap.xml through the Next.js sitemap file convention and list every public page, keeping private and signed in pages out of it.

- Generate robots.txt through the Next.js robots file convention, allow the public pages, keep crawl traps and account pages out, and point the file at the sitemap.

- Serve the site over HTTPS only, which Vercel does by default, and make the www and bare domain versions redirect to one chosen version.

## Keep page experience inside Google's lines

- Aim for the Core Web Vitals thresholds Google publishes, with the largest content loading in under 2.5 seconds, interaction delay under 200 milliseconds, and layout shift under 0.1, and check the live site with PageSpeed Insights before launch.

- Make every page work on a phone first, with tap targets that are easy to hit and text that reads without zooming, because Google indexes the mobile version.

- Avoid popups or interstitials that cover the main content on arrival, which Google counts against the page.

## Add structured data only where it fits

- Add JSON-LD structured data for the types the app genuinely has, such as Organization, Product, Article, or FAQPage, following the schemas Google documents, and validate it with Google's Rich Results Test.

- Keep the structured data honest and matching what a visitor can see on the page, because data about things the page does not show can get the page dropped from rich results.

## Verify and measure with Search Console

- Add the site to Google Search Console with the user, verify ownership, and submit the sitemap as the final launch step.

- Check the indexing report after a few days and fix any public page Google could not crawl or chose not to index.

- Judge success by clicks and conversions in Search Console rather than by ranking checks alone, and improve the pages people almost click by strengthening their titles and content.

## Stay clear of what Google penalizes

- Write content for people first, drawn from what the app and its owner actually know, rather than generating piles of thin pages to chase searches. Google calls mass produced low value content scaled content abuse, and it can sink the whole site.

- Never cloak, stuff keywords, buy links, or build doorway pages aimed at one search phrase each, and do not create a special machine readable file for AI search. Google has said its search does not use llms.txt, and classic fundamentals are what its AI answers draw from.
