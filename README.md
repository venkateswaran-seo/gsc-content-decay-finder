# GSC Content Decay Finder

Python SEO automation tool that uses Google Search Console API data to find pages losing clicks, impressions and CTR over time.

## Problem

Pages slowly lose traffic due to outdated content, ranking drops, CTR decline and competitor updates. Manual checking in Search Console is slow and easy to miss.

## What This Tool Does

- Pulls page-level clicks, impressions, CTR and position from Google Search Console API
- Compares current period vs previous period
- Calculates click change, impression change and CTR change
- Flags decaying pages that need refresh, internal linking or consolidation
- Exports a prioritized CSV for action

## Method

1. Authenticate with Google Search Console API using OAuth
2. Fetch page data for two date ranges
3. Merge current and previous period with pandas
4. Calculate percentage change and absolute click loss
5. Sort by business impact, not only percentage

## Output Columns

Page | Clicks Current | Clicks Previous | Click Change % | Impressions Current | Impressions Previous | CTR Current | CTR Previous | Position | Recommended Action

## Recommended Actions

- High impressions, CTR drop: rewrite title and meta description, add FAQ / answer block
- Clicks and position drop: refresh content, add internal links, update proof and date
- Duplicate intent pages: consolidate to one primary URL
- Thin page with traffic loss: expand content or merge

## Tech Stack

Python | Google Colab | Google Search Console API | pandas

## Safety Note

No API keys, OAuth secrets or client data are included in this repository. Users must add their own credentials locally.

## Author

Venkateswaran C - SEO Specialist  
LinkedIn: https://www.linkedin.com/in/venkates-waran-seo
