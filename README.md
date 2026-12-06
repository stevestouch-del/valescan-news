# ValeScan news articles

`articles.json` holds the articles shown at https://valescan.app/news/. The website reads this file every few minutes, so a commit to `main` goes live on its own.

Each article needs: slug, date (YYYY-MM-DD; future dates stay hidden until that day), title, description (200 characters or fewer), kicker, h1, intro, paragraphs (2+), takeaways (2+), sources (1+, https), relatedGuides. An entry that fails these checks is skipped, not shown.

`promo.json` (optional) shows an offer box on every news page until its `until` date (UK time), then it disappears by itself. Set `"active": false` to hide it sooner.

`layout.css` (optional) is added after the news pages' built-in styles, to adjust the look without republishing the site.
