# M_Cre8tive website (Netlify)

Plain HTML/CSS, no build step.

## Deploy
1. Log in to app.netlify.com > Add new site > Deploy manually.
2. Drag this whole folder (the one containing index.html) onto the page.
3. Site settings > Domain management > add mcre8tive.com and follow the DNS steps.
4. Forms: Netlify detects the "free-audit" form automatically after the first deploy.
   Go to Site > Forms > Form notifications to get an email for each submission.

Later: push this folder to a GitHub repo and connect it in Netlify so every change deploys automatically.

## Still to replace (search for "[")
- Stats: sites launched, average rating
- Client logos (put files in /assets/img/clients/)
- Case study cards, testimonials
- Email, WhatsApp number, Calendly link (thank-you page)

## Editing services, packages and prices
All text and prices for /services/, the five service pages and /pricing/ live in _build/content.py.
Edit that file, then run:  python3 _build/build.py   (needs Python 3), and redeploy.
PRICES ARE SAMPLES: replace them before launch (also the 4 price cards on index.html).

## Pages not built yet (links currently go to the 404 page)
/work/ (case studies), /about/, /blog/, /privacy/, /terms/
