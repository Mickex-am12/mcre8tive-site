# Publishing a new blog post on mcre8tive.com

This repository is the live website. Netlify publishes the `main` branch automatically,
so a pushed commit goes live within a minute or two. There is no build step on Netlify:
the HTML is built here with Python and committed.

## Steps for each new post

1. Open `_build/CONTENT_PLAN.md`. Take the first topic marked `[ ]`.
   Skip any topic that overlaps an existing post in `_build/posts.py`.
   Topics under "Problems people are asking about now" come first.

## Finding problems on the Squarespace Forum

Michael wants posts that solve problems people have right now. The Squarespace Forum
(https://forum.squarespace.com/) is public, so read it with WebFetch; no sign-in is needed.

- Before writing, open the forum thread(s) named next to the topic, or search the forum for
  it, to see how people describe the problem and what they have already tried. Write the
  post around that: the symptom in their words in the title or intro, then the fix.
- The fix must come from official sources (Squarespace Help, Google, Meta and so on) read in
  this run, not from forum replies. A forum thread shows the problem; it is not a source for
  facts. Don't cite forum threads as sources for numbers.
- Never copy forum posts, quote them, or name or describe forum users or their sites.
- When fewer than 4 forum topics are left, read the latest topics in the SEO, Commerce,
  Pages & Content and Squarespace products sections, and add new ones that come up again
  and again (several threads, or a thread with many views) and that fit Michael's services.
  Write each like the existing ones, with the section and thread title in brackets.
- Never post, reply or sign in on the forum.
2. Research it on the web. Use current, primary sources (official pricing pages,
   Google/Meta documentation, platform help centres, reputable industry studies).
   Every price, statistic and feature claim must come from a source you read today.
   Never invent statistics, client stories, quotes or results.
3. Write the post as a new dict at the TOP of the `POSTS` list in `_build/posts.py`,
   with the same fields as the existing posts:
   - `slug`: short, lowercase, hyphenated, matching the main search phrase.
   - `category`: one of Web Design, SEO, Paid Ads, Automation, Social Media, Email Marketing.
   - `date`: today's date, YYYY-MM-DD (Africa/Lagos).
   - `read`: estimated reading time, e.g. "7 min read" (about 230 words a minute).
   - `title`: the question or promise a small business owner would search for.
   - `seo_title`: under 60 characters, ending "| M_Cre8tive".
   - `meta`: 140 to 160 characters, with the answer in it.
   - `summary`: the direct answer in 2 to 4 sentences. It is shown as "Quick answer"
     and is what AI search tools quote, so it must stand on its own.
   - `body`: HTML, 1,200 to 1,800 words. Use `<h2>`/`<h3>`, short paragraphs,
     `<ul>`/`<ol>`, and a `<div class="table-wrap"><table>…</table></div>` where a comparison helps.
     Link to 1 or 2 relevant pages on the site (a service page under /services/,
     /pricing/, or an earlier post) with plain `<a href="/…/">` links.
     End with a short section on what to do next that mentions the free website audit (`/#audit`).
   - `faqs`: 4 or 5 `(question, answer)` tuples; answers 1 to 3 sentences.
   - `sources`: list of `(name, url)` tuples for every source used.
   Escape any `"""` inside body text. Write in plain, friendly British-neutral English
   for small business owners in the US, UK and Canada. Voice: Michael, first person
   where natural ("I usually recommend…"). No hype, no emoji, no filler.
4. Run `python3 _build/build.py`. It rebuilds every page, the blog index, the
   homepage's latest-posts cards, `sitemap.xml` and `llms.txt`. It also makes each post's
   social preview image (1200x630, from the post's title and category) at
   `assets/img/blog/<slug>.jpg` with `_build/og.py`, and uses it for the post's `og:image`
   and JSON-LD `image`. Needs Pillow (`pip install Pillow --break-system-packages` if missing).
5. Check: the build printed no errors; `blog/<slug>/index.html` exists; the page's
   JSON-LD parses (`python3 -c` with `json.loads`); no `{{`, `None` or `TODO` in the output.
   Open `assets/img/blog/<slug>.jpg` and check the title is fully visible and reads well.
   Commit the new image with the post.
6. Mark the topic `[x]` in `CONTENT_PLAN.md` with the date and slug.
   When fewer than 6 topics are left, add 10 new ones in the same style, based on
   what small business owners are searching for now and on Michael's services.
7. Commit with message `Blog: <title>` and push to `main`. Commit as
   `git -c user.name="Michael Adeyemi" -c user.email="101304251+Mickex-am12@users.noreply.github.com" commit ...`.
   Netlify's free plan only deploys commits from this GitHub account; any other author email makes the deploy fail.
8. After it is live, confirm `https://mcre8tive.com/blog/<slug>/` loads, then report
   the title and link.
9. Share it on LinkedIn through the Buffer connector, only once the post is live.
   - Buffer organisation "My organization" (`6b0fb21dcac8b0d6698e1e12`), LinkedIn profile
     channel "Michael Adeyemi" (`6b0fd2878541f09ecb192e36`). Check with `list_channels`
     that this channel is still there and connected.
   - Upload the preview image with `upload_asset` from its public URL,
     `https://mcre8tive.com/assets/img/blog/<slug>.jpg`. Buffer fetching it is also a
     sign the deploy is live.
   - Create one image post (`create_post`, `schedulingType` automatic, `mode` shareNow) with
     the image attached and alt text giving the post title. Text: 150 to 250 words in
     Michael's voice; open with the question or problem, give the answer and 2 to 4 key
     points, end with `Read it here: https://mcre8tive.com/blog/<slug>/` and 3 or 4
     hashtags. Every number must appear in the blog post and its sources. No emoji, no hype.
     LinkedIn Articles can't be published through Buffer, so this is a regular post.
   - Check with `get_post` that the status becomes sent. If Buffer fails, try once more;
     if it still fails, report it. The blog post stays published either way, and never
     post the same article twice.

## Rules

- One post per run. Quality over volume: Google's spam policies penalise mass-produced,
  low-value pages, so each post must answer its question better than what ranks today.
- Never change prices, services, reviews, contact details, legal pages or design
  unless the task says so.
- If research can't support a solid post on the topic, pick the next topic instead.
