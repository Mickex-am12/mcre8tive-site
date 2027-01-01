# Blog posts for mcre8tive.com. Body is HTML. Edit here, then run: python3 _build/build.py
# Facts and prices were checked in December 2026; recheck sources before major updates.

POSTS = [
{
  "slug": "squarespace-emails-going-to-spam",
  "category": "Web Design",
  "date": "2027-01-01",
  "read": "7 min read",
  "title": "Squarespace Order Confirmations and Form Emails Going to Spam? How to Fix It",
  "seo_title": "Squarespace Emails Going to Spam: How to Fix | M_Cre8tive",
  "meta": "Squarespace emails in spam? Use the default From address with your own Reply-To, allowlist form-submission@squarespace.info and verify your domain.",
  "summary": "Squarespace order confirmations usually land in spam when the From address uses your own domain, because the emails are sent by Squarespace rather than your email provider and can fail your domain's authentication checks. Squarespace's own fix is to use its default From address (no-reply@squarespace.info) and put your business email in the Reply-To field. Form submission emails come from form-submission@squarespace.info, so add that address to a filter or safe senders list. For Email Campaigns, verify your sending domain.",
  "body": """
<p>You've set up your Squarespace shop or contact form, everything looks right, and then a customer tells you their order confirmation went to spam. Or you find a week's worth of enquiries sitting in your own junk folder. It's one of the most common email problems on Squarespace, and it usually has a simple cause. Below I'll explain why it happens, then walk through the fixes for each type of email your site sends: customer notifications (order confirmations, receipts and so on), form submission emails, and Email Campaigns.</p>

<h2>Why Squarespace emails end up in spam</h2>
<p>Your site sends three different kinds of email, and they behave differently:</p>
<ul>
<li><strong>Customer notifications</strong>: order confirmations, payment receipts, shipping updates, account emails, donation receipts and invoices, sent to your customers.</li>
<li><strong>Form submission emails</strong>: the copy of each form entry that's sent to you.</li>
<li><strong>Email Campaigns</strong>: newsletters and marketing emails you send to a mailing list.</li>
</ul>
<p>All three are sent by Squarespace's mail servers, not by your own email provider. That matters because of how Gmail, Outlook and other providers decide what's trustworthy. They check three things, known as SPF, DKIM and DMARC:</p>
<ul>
<li><strong>SPF</strong> lists which servers are allowed to send email for your domain.</li>
<li><strong>DKIM</strong> adds a digital signature that proves an email really came from your domain.</li>
<li><strong>DMARC</strong> tells receiving servers what to do when an email claims to be from your domain but fails those checks.</li>
</ul>
<p>Google explains that DMARC passes or fails a message based on how closely the domain in the From address matches the domain that passed SPF or DKIM. If your domain's DMARC policy is set to "quarantine", failing messages go to the recipient's spam folder; if it's set to "reject", they're bounced back and never arrive at all. Google also says that when a third-party service sends email for you, you must make sure those messages pass SPF and DKIM.</p>
<p>So if your order confirmations say they're from hello@yourbusiness.com, but they're sent by Squarespace's servers, your domain's checks may not recognise them. That's why Squarespace itself warns that using a custom domain email address in the From field "can sometimes cause emails to be marked as spam".</p>

<h2>Fix 1: Use the default From address for customer notifications</h2>
<p>This is the fix Squarespace recommends, and it's the one I start with for clients. You keep your own address for replies, but let Squarespace send from its own address, which its servers are authorised to use.</p>
<ol>
<li>Open <strong>Customer notifications</strong> in your site's settings.</li>
<li>Click <strong>Business settings</strong> and find the <strong>Reply-To and From Email addresses</strong> section.</li>
<li>Set the <strong>From Email</strong> to Squarespace's default address. Squarespace suggests no-reply@squarespace.info if customers are reporting spam, and it fills this address in automatically if you use a Gmail or Yahoo address.</li>
<li>Put your real business address in the <strong>Reply-To Email</strong> field. Squarespace says this is the address customers reply to from automatic store emails, invoices and documents. It must be a valid address, or the emails won't send.</li>
<li>Save, then place a test order (or ask a friend to) and check it arrives in the inbox for Gmail and Outlook addresses.</li>
</ol>
<p>Customers still see your site title as the sender name in most email apps, and their replies still reach you. Squarespace recommends choosing a site title that represents your brand for that reason, so check it's your business name rather than something like "My Site".</p>
<p>While you're in the customer notifications panel, it's worth reading through your confirmation emails. A clear subject line and your business name at the top make it obvious to customers that the email is expected, which helps them trust it.</p>

<h2>Fix 2: Stop form submission emails going to your own spam folder</h2>
<p>Form submission emails are a slightly different problem: they're sent to you, not your customers, and a missed one can mean a lost lead. Squarespace sends them from form-submission@squarespace.info (it used to be no-reply@squarespace.info) to the email address set on each form. By default, that's the account email of the site owner or contributor who added the form.</p>
<p>Squarespace's advice is to add form-submission@squarespace.info to a rule or filter that accepts all email from it. Here's how in the two most common inboxes:</p>
<h3>Gmail or Google Workspace</h3>
<ol>
<li>If any form emails are already in Spam, open them and click <strong>Not spam</strong>.</li>
<li>Click the search options in the Gmail search bar and enter form-submission@squarespace.info next to <strong>From</strong>.</li>
<li>Click <strong>Create filter</strong>, tick <strong>Never send it to Spam</strong>, and click <strong>Create filter</strong> again.</li>
</ol>
<h3>Outlook.com, Hotmail or Outlook on the web</h3>
<ol>
<li>Go to <strong>Settings</strong>, then <strong>Mail</strong>, then <strong>Block or allow</strong>.</li>
<li>Type form-submission@squarespace.info in the box for safe senders and add it.</li>
<li>Click <strong>Save</strong>.</li>
</ol>
<p>Microsoft notes that your mailbox server's own junk filtering can still catch messages before they reach you, so if you're on a company Microsoft 365 account, your IT admin may need to allow the address too.</p>

<h3>Check the form is sending to the right place</h3>
<p>If form emails aren't arriving at all, not even in spam, check these before anything else:</p>
<ul>
<li><strong>The notification address.</strong> Each form can only send to one email address, set in the form block's Email Notifications settings. It's easy to forget it's still going to an old address or a former contributor's account.</li>
<li><strong>Whether your site is still on a trial.</strong> Squarespace disables form emails on trial sites and recommends Google Drive or Mailchimp storage instead.</li>
<li><strong>A second place to keep submissions.</strong> If your form has a required email field, submitters also appear under Form Submitters in the Lists &amp; Segments panel. Connecting Google Drive storage is another option; Squarespace sends a backup email if that connection fails, so the submission isn't lost.</li>
</ul>
<p>Once enquiries are reliably reaching you, the next step is making sure enough of them come in. My guide to <a href="/blog/website-visitors-no-enquiries/">why website visitors aren't turning into enquiries</a> covers that side.</p>

<h2>Fix 3: Verify your domain for Email Campaigns</h2>
<p>Email Campaigns work differently from customer notifications: here Squarespace asks you to verify the address and domain you send from, and it says verification is what keeps campaigns out of spam folders.</p>
<div class="table-wrap"><table>
<thead><tr><th>Where your domain is managed</th><th>What you need to do</th></tr></thead>
<tbody>
<tr><td>Registered or managed with Squarespace</td><td>Verifies automatically, with no DNS changes needed.</td></tr>
<tr><td>Third-party registrar (GoDaddy, Namecheap and so on)</td><td>Complete the domain verification step. If it fails, Squarespace suggests using the Email Campaigns preset in your domain's DNS settings. DNS changes can take up to 48 hours.</td></tr>
<tr><td>A free address such as Gmail</td><td>Squarespace sends from a generated sqspmail.com address that subscribers can see. It recommends a custom domain email instead.</td></tr>
</tbody></table></div>
<p>One thing to watch: if your domain's DMARC policy is set to reject, Squarespace won't let you use that sender address until the domain is verified.</p>

<h2>Why this got stricter: Gmail and Outlook's sender rules</h2>
<p>If your emails used to arrive fine and recently started going to spam, the big email providers have tightened their rules. Since 1 February 2024, Google has required everyone sending to Gmail accounts to set up SPF or DKIM, and asks senders to keep their spam rate below 0.3% (ideally below 0.1%). Senders of more than 5,000 messages a day must also have DMARC, with the From domain aligned.</p>
<p>Microsoft followed with similar rules for Outlook.com, Hotmail and Live addresses from 5 May 2025, for domains sending more than 5,000 emails a day. It decided to reject messages that fail, rather than send them to Junk, and says safe sender lists won't get around it.</p>
<p>Most small businesses don't send anywhere near 5,000 emails a day. But these rules are why emails from your domain that aren't properly authenticated are treated with more suspicion than they used to be, and why the fixes above matter.</p>

<h2>If emails from your own domain still go to spam</h2>
<p>Sometimes the problem isn't Squarespace but your domain's email setup in general, for example if everyday emails from your Google Workspace or Microsoft 365 account also land in spam. A few checks help:</p>
<ul>
<li><strong>Look at a message's full header.</strong> In Gmail, open the email, click More next to Reply, then Show original. You can paste the header into Google's free Admin Toolbox Messageheader tool to see what went wrong.</li>
<li><strong>Add every service that sends for you to your SPF record.</strong> Google's contact form troubleshooting guide notes that the form itself is rarely the problem; it's usually how the sending service is authenticated. Each third-party sender needs to be included in your SPF record or set up with DKIM.</li>
<li><strong>Don't jump straight to a strict DMARC policy.</strong> Google recommends starting with a policy of "none" and reading the reports before moving to quarantine or reject, so you don't block your own legitimate email.</li>
</ul>
<p>DNS records are easy to get slightly wrong, and a mistake can stop your business email working entirely, so if you're not comfortable editing them, get help.</p>

<h2>What to do next</h2>
<p>Start with the quick wins: switch your customer notifications to the default From address with your own Reply-To, set up a filter for form-submission@squarespace.info, and send yourself a test order and a test form entry. Then verify your domain if you use Email Campaigns. If you'd like me to look over your Squarespace setup, including forms, notifications and the rest of the site, <a href="/#audit">get a free website audit</a>. You can also see how I build and fix Squarespace sites on my <a href="/services/web-design/">web design page</a>.</p>
""",
  "faqs": [
    ("Why are my Squarespace order confirmation emails going to spam?", "Usually because the From address uses your own domain while Squarespace's servers send the email, so it can fail your domain's SPF, DKIM or DMARC checks. Squarespace recommends using its default From address and putting your business email in the Reply-To field."),
    ("What email address do Squarespace form submissions come from?", "Form submission emails come from form-submission@squarespace.info, which replaced no-reply@squarespace.info. Add it to a filter or safe senders list so enquiries don't land in spam."),
    ("Will customers still be able to reply to me if I use Squarespace's From address?", "Yes. Replies go to the address in the Reply-To Email field, so set that to your business email. It must be a valid address, or the emails won't send."),
    ("Why am I not getting form emails on my Squarespace trial site?", "Squarespace disables form emails on trial sites. It recommends connecting Google Drive or Mailchimp storage to collect submissions until the site is on a paid plan."),
    ("Do I need to verify my domain for Squarespace Email Campaigns?", "Domains registered or managed with Squarespace verify automatically. Domains at another registrar need verifying, which Squarespace says keeps campaigns out of spam folders; DNS changes can take up to 48 hours."),
  ],
  "sources": [
    ("Squarespace Help: Customize the email notifications your site sends", "https://support.squarespace.com/hc/en-us/articles/43010601832077-Customize-the-email-notifications-your-site-sends"),
    ("Squarespace Help: Email notifications your site sends", "https://support.squarespace.com/hc/en-us/articles/360049390031-Customer-email-notifications"),
    ("Squarespace Help: Set up form and newsletter storage", "https://support.squarespace.com/hc/en-us/articles/205814638-Set-up-form-and-newsletter-storage"),
    ("Squarespace Help: Troubleshooting form issues", "https://support.squarespace.com/hc/en-us/articles/205813938-Troubleshooting-form-issues"),
    ("Squarespace Help: Set up sender details for Email Campaigns", "https://support.squarespace.com/hc/en-us/articles/360001280728-Set-up-sender-details-for-Email-Campaigns"),
    ("Google Workspace Help: Set up DMARC", "https://knowledge.workspace.google.com/admin/security/set-up-dmarc"),
    ("Google Workspace Help: Troubleshoot Gmail not getting contact form messages", "https://knowledge.workspace.google.com/admin/support/troubleshooting/troubleshoot-gmail-not-getting-contact-form-messages?hl=en"),
    ("Gmail Help: Email sender guidelines", "https://support.google.com/mail/answer/81126?hl=en"),
    ("Gmail Help: Fix issues with valid emails in Spam", "https://support.google.com/mail/answer/16457426?hl=en"),
    ("Gmail Help: Trace an email with its full header", "https://support.google.com/mail/answer/29436?hl=en"),
    ("Microsoft Support: Block or allow (junk email settings)", "https://support.microsoft.com/en-us/outlook/block-or-allow-junk-email-settings"),
    ("Microsoft Tech Community: Outlook's new requirements for high-volume senders", "https://techcommunity.microsoft.com/blog/microsoftthreatprotectionblog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730"),
  ],
},
{
  "slug": "google-ads-budget",
  "category": "Paid Ads",
  "date": "2026-12-30",
  "read": "7 min read",
  "title": "How Much Should a Small Business Spend on Google Ads per Month?",
  "seo_title": "How Much to Spend on Google Ads per Month | M_Cre8tive",
  "meta": "Set your Google Ads budget from leads, not guesswork: leads wanted × cost per lead. At 2026 averages, 10 to 20 leads costs roughly $300 to $2,600 a month.",
  "summary": "Work your Google Ads budget out backwards: the number of leads you want each month multiplied by the cost per lead in your industry. LocaliQ's 2026 benchmarks put the average search cost per lead at $66.69, so 10 to 20 leads a month typically means about $670 to $1,330 in ad spend, from around $300 for auto repair to over $2,600 for law firms. Divide the monthly figure by 30.4 to get your daily budget, and add any management fee on top.",
  "body": """
<p>"How much should I put into Google Ads?" usually comes right after "should I run Google Ads at all?" The honest answer is that there's no single right number, but there is a right way to work it out. Instead of picking a round figure like $500 and hoping, start from how many enquiries you want and what each one is likely to cost in your industry. Below is the method I use with clients, the current benchmark numbers to plug into it, and how Google actually spends your budget once you set it.</p>

<h2>The simple formula</h2>
<p>There are two ways to size a Google Ads budget, and both start from leads.</p>
<ol>
<li><strong>From cost per lead:</strong> monthly budget = leads you want × average cost per lead in your industry.</li>
<li><strong>From clicks:</strong> clicks needed = leads you want ÷ conversion rate. Then monthly budget = clicks needed × average cost per click.</li>
</ol>
<p>For example, using LocaliQ's 2026 all-industry averages (a $5.42 cost per click and an 8.18% conversion rate), 15 leads would need about 183 clicks, or roughly $990 a month. Using the average cost per lead of $66.69 instead, 15 leads comes to about $1,000. The two methods won't always match exactly, because the averages are calculated separately, but they'll put you in the same range.</p>
<p>Once you have a monthly figure, divide it by 30.4 to get your average daily budget, which is the number Google Ads actually asks for. A $1,000 monthly budget is about $33 a day.</p>

<h2>What leads cost in your industry</h2>
<p>These are search advertising benchmarks from LocaliQ and WordStream's 2026 report, based on thousands of their customers' campaigns. I've used the report's cost per lead to show what 10 and 20 leads a month would cost, rounded to the nearest $10.</p>
<div class="table-wrap"><table>
<thead><tr><th>Industry</th><th>Avg. cost per click</th><th>Avg. cost per lead</th><th>10 leads a month</th><th>20 leads a month</th><th>Daily budget for 20 leads</th></tr></thead>
<tbody>
<tr><td>Attorneys and legal services</td><td>$9.87</td><td>$131.63</td><td>$1,320</td><td>$2,630</td><td>about $87</td></tr>
<tr><td>Business services</td><td>$5.87</td><td>$93.69</td><td>$940</td><td>$1,870</td><td>about $62</td></tr>
<tr><td>Home and home improvement</td><td>$8.33</td><td>$90.92</td><td>$910</td><td>$1,820</td><td>about $60</td></tr>
<tr><td>Dentists and dental services</td><td>$8.00</td><td>$72.97</td><td>$730</td><td>$1,460</td><td>about $48</td></tr>
<tr><td>Health and fitness</td><td>$6.17</td><td>$67.36</td><td>$670</td><td>$1,350</td><td>about $44</td></tr>
<tr><td>Beauty and personal care</td><td>$4.62</td><td>$39.25</td><td>$390</td><td>$790</td><td>about $26</td></tr>
<tr><td>Automotive repair, service and parts</td><td>$4.35</td><td>$29.96</td><td>$300</td><td>$600</td><td>about $20</td></tr>
</tbody></table></div>
<p>Treat these as a starting point, not a quote. Averages hide a lot: a plumber in a big city will usually pay more than one in a small town, and your own landing page and offer will move your conversion rate up or down. Costs in the UK and Canada will also differ from these figures, so check your own market (more on that below).</p>

<h2>How many leads should you aim for?</h2>
<p>The number of leads you plan for matters as much as the cost of each one, because too small a budget gives you too little data to judge anything. Two things help set it.</p>
<h3>What a customer is worth</h3>
<p>Start with how many leads turn into paying customers and what a customer is worth to you. If you close one in three leads and an average job brings in $1,200 of profit, ten leads should produce three or four customers, which easily covers a $910 spend in home improvement. If a customer is worth $80, the same spend won't pay back, and you'd need a cheaper channel or a higher-value offer first.</p>
<h3>Enough data for Google's automated bidding</h3>
<p>Most campaigns now use Smart Bidding, where Google sets bids automatically to get you conversions. Google says you need conversion tracking switched on to use it, and recommends judging performance over a period with at least 30 conversions, such as a month or longer. You can start Target CPA bidding with no conversion history, but it works best once it has data to learn from.</p>
<p>At the all-industry average cost per lead, 30 conversions a month works out at about $2,000. Many small businesses start below that, and that's fine. Just keep the campaign narrow (your main service, your main area, a tight set of keywords) so the budget isn't spread across too many places to learn anything, and judge it over a longer period.</p>

<h2>Check your own market with Keyword Planner</h2>
<p>Benchmarks tell you what's typical. Google's free Keyword Planner, inside your Google Ads account, tells you what the searches you actually care about cost in your area. For each keyword it shows a "top of page bid" range: the low end approximates the 20th percentile of what advertisers have historically paid for a top-of-page position, and the high end approximates the 80th percentile, based on your location and network settings.</p>
<p>A practical check: take the high end for your main keywords and multiply it by the number of clicks you want a day. If your budget only buys a handful of clicks a day at those prices, either narrow your keywords and location, or raise the budget. Google notes some limits worth knowing: bid ranges are based on the last 30 days of data, new accounts get forecasts based on average data across all advertisers, and forecasts for small geographic areas are less accurate.</p>

<h2>How Google actually spends your budget</h2>
<p>This catches a lot of people out. Your daily budget is an <em>average</em>, not a hard daily cap. Google spends more on days when clicks and conversions are more likely and less on quieter days. According to Google Ads Help:</p>
<ul>
<li>On any single day, most campaigns can spend up to <strong>two times</strong> your average daily budget.</li>
<li>Over a month, you won't be charged more than <strong>30.4 times</strong> your average daily budget (30.4 being the average number of days in a month).</li>
</ul>
<p>So a $40 daily budget might spend $70 on a Monday and $15 on a Sunday, but you won't pay more than $1,216 for the month. Set the daily figure based on what you're comfortable spending over a whole month, not on any one day.</p>
<h3>The "Limited by budget" status</h3>
<p>If a campaign shows "Limited by budget", Google is telling you the campaign could get more traffic, or is underperforming, because of its budget. Google will often suggest a higher recommended budget. That isn't automatically a reason to spend more. If the campaign is already profitable, raising the budget is worth testing. If it isn't, fix the targeting, keywords or landing page first; more budget will just buy more of the same results.</p>

<h2>A pay-per-lead alternative: Local Services Ads</h2>
<p>If you're a local service business such as a plumber, cleaner or locksmith, Local Services Ads may suit a small budget better. You pay for valid leads (calls, messages or bookings) rather than clicks, and you set an average weekly budget instead of a daily one. Google says leads are checked when the customer first gets in touch, and lead quality is reassessed over 30 days, with some low-quality leads credited automatically.</p>
<p>These ads are changing. Google is moving Local Services Ads into Google Ads as Performance Max campaigns with pay-per-lead goals. The first US advertisers began moving in August 2026, broader US groups follow in late 2026, and non-US accounts move in 2027. Under the new setup, your monthly spend won't exceed your daily average (weekly budget divided by 7) multiplied by 30.4. If you're already running them, watch for Google's emails, which arrive 14 days and 7 days before your account moves.</p>

<h2>When to raise or lower your budget</h2>
<ul>
<li><strong>Raise it</strong> when your cost per customer (not just per lead) is comfortably below what a customer is worth, and the campaign shows "Limited by budget".</li>
<li><strong>Hold it</strong> for the first four to six weeks while you collect data, unless something is clearly broken.</li>
<li><strong>Lower it, or pause and fix,</strong> when leads come in but don't turn into customers, or when you're paying for clicks that never convert. That's usually a keyword or website problem, not a budget problem.</li>
<li><strong>Change it gradually.</strong> Big swings make it harder to tell what caused a change in results.</li>
</ul>
<p>If you're still deciding between platforms, my comparison of <a href="/blog/google-ads-vs-meta-ads/">Google Ads vs Meta Ads</a> covers when each makes sense.</p>

<h2>Don't forget the costs around the ad spend</h2>
<p>Your Google Ads budget is only the money paid to Google. If someone manages the account for you, their fee is on top, so budget for both. You can see how I price ads management on my <a href="/pricing/">pricing page</a>. And the cheapest way to lower your cost per lead is usually not a smaller budget but a better landing page: a page that converts twice as well halves what each lead costs.</p>

<h2>What to do next</h2>
<p>Pick the number of leads you want a month, multiply it by your industry's cost per lead, check your main keywords in Keyword Planner, and divide by 30.4 for your daily budget. Then make sure conversion tracking works before you spend anything. If you'd like a second pair of eyes before you start, <a href="/#audit">get a free website audit</a> and I'll show you what to fix on your site so your ad budget turns into enquiries, not just clicks.</p>
""",
  "faqs": [
    ("What is a good monthly Google Ads budget for a small business?", "Multiply the leads you want each month by your industry's cost per lead. At LocaliQ's 2026 average of $66.69 per lead, 10 to 20 leads costs about $670 to $1,330 a month, but it ranges from around $300 in auto repair to over $2,600 for law firms."),
    ("Can I run Google Ads with $10 a day?", "You can, but at the 2026 average search cost per click of $5.42, $10 a day buys fewer than two clicks a day. If you start small, keep the campaign to one service and one area so you collect useful data."),
    ("Can Google Ads spend more than my daily budget?", "Yes. Most campaigns can spend up to twice the average daily budget on a single day, but Google won't charge you more than 30.4 times your average daily budget in a month."),
    ("How long should I test a Google Ads budget before changing it?", "Give a new campaign four to six weeks with stable settings and working conversion tracking. Google recommends judging Smart Bidding over a period with at least 30 conversions."),
    ("Does the budget include management fees?", "No. Your Google Ads budget is what you pay Google for clicks. If an agency or freelancer manages the account, their fee is separate."),
  ],
  "sources": [
    ("LocaliQ: 2026 Search Advertising Benchmarks", "https://localiq.com/blog/search-advertising-benchmarks/"),
    ("Google Ads Help: About average daily budgets", "https://support.google.com/google-ads/answer/6385083"),
    ("Google Ads Help: About Smart Bidding", "https://support.google.com/google-ads/answer/7065882"),
    ("Google Ads Help: About Target CPA bidding", "https://support.google.com/google-ads/answer/6268632"),
    ("Google Ads Help: About Keyword Planner forecasts", "https://support.google.com/google-ads/answer/3022575"),
    ('Google Ads Help: Fix "Limited by budget" status', "https://support.google.com/google-ads/answer/6385220"),
    ("Google Local Services Ads Help: How leads work", "https://support.google.com/localservices/answer/7195435"),
    ("Google Ads Help: Local Services Ads transition to Performance Max campaigns with pay-per-lead goals", "https://support.google.com/google-ads/answer/17213585"),
  ],
},
{
  "slug": "squarespace-seo-settings",
  "category": "SEO",
  "date": "2026-12-28",
  "read": "7 min read",
  "title": "Squarespace SEO: The Settings Most Sites Get Wrong",
  "seo_title": "Squarespace SEO Settings Most Sites Get Wrong | M_Cre8tive",
  "meta": "Most Squarespace SEO problems are settings: hidden pages, blank SEO descriptions, missing redirects, messy slugs and no Search Console. Here's how to fix each.",
  "summary": "Squarespace handles the technical basics for you, including a sitemap, mobile layouts, structured data and redirects from extra domains. What it can't do is fill in your settings. The mistakes I see most are pages accidentally hidden from search, blank or repeated SEO titles and descriptions, URL slugs changed without a 301 redirect in URL mappings, random-character blog URLs, missing image alt text, SSL not set to Secure, and Google Search Console never connected. Each one takes minutes to fix.",
  "body": """
<p>Squarespace sites can rank perfectly well on Google. When one of my clients' Squarespace sites isn't showing up, the cause is rarely the platform. It's usually a setting: a page someone hid during the build and forgot about, a slug that was renamed without a redirect, or SEO descriptions that were never filled in. Below are the settings I check first on every Squarespace site, with the menu paths from Squarespace's own help centre, so you can work through them yourself.</p>

<h2>What Squarespace already does for you</h2>
<p>It helps to know what you don't need to worry about. According to Squarespace, every site automatically gets:</p>
<ul>
<li>A sitemap at <code>yourdomain.com/sitemap.xml</code>, updated automatically when you add or remove content (usually within an hour, and up to 24 hours).</li>
<li>Clean, static URLs such as <code>yoursite.com/about</code>.</li>
<li>Structured data for websites, organisations, local businesses, blog posts, events and products.</li>
<li>Mobile-optimised layouts.</li>
<li>301 redirects from any extra custom domains you've connected to your primary domain.</li>
</ul>
<p>So you don't need plugins or code for the basics. What Squarespace leaves to you is the content of your settings, and that's where most sites slip.</p>

<h2>1. Pages accidentally hidden from search</h2>
<p>This is the one that does the most damage, because a hidden page can't rank at all. Squarespace lists the common reasons a site or page doesn't appear in Google, and several are switches that are easy to leave on after a build:</p>
<ul>
<li><strong>Site-wide crawler block.</strong> In the Settings panel, under <strong>Crawlers</strong>, there's a box called "Block search engine crawlers". When it's checked, Squarespace adds <code>Disallow: /</code> to your robots.txt and search engines won't index the site, even though visitors can still see it.</li>
<li><strong>"Hide page from search results".</strong> In each page's settings, on the <strong>SEO</strong> tab. Hiding a collection page, such as your blog or shop, also hides every item in it.</li>
<li><strong>A noindex tag in code injection.</strong> Sometimes added by a designer to keep a page out of search during development.</li>
<li><strong>Passwords and disabled pages.</strong> A site-wide password, page password or unticked "Enable" box all keep pages out of Google. So does leaving the site on a trial, which Squarespace says is hidden from search engines.</li>
</ul>
<p>The quickest check is to open <code>yourdomain.com/sitemap.xml</code>. Squarespace leaves hidden, disabled and password-protected pages out of the sitemap, so if an important page isn't listed there, one of these settings is the likely reason.</p>

<h3>The AI crawler checkbox</h3>
<p>On the same Crawlers screen there's a second box: "Block known artificial intelligence crawlers". It's unchecked by default. Squarespace's list of bots it blocks includes GPTBot, ClaudeBot, Google-Extended, CCBot and more than 20 others. Squarespace warns that excluding AI crawlers "might negatively impact your site traffic", and its AI search guide says to uncheck it if you want to appear in AI-powered results. If someone ticked it without thinking about the trade-off, it's worth a second look. I covered how AI search tools find businesses in <a href="/blog/show-up-in-ai-search/">how to show up in ChatGPT and AI Overviews</a>.</p>

<h2>2. Weak or duplicate SEO titles</h2>
<p>Squarespace builds the title that appears in Google and browser tabs from a format you set once. You'll find it in the <strong>SEO</strong> panel (now labelled SEO/AI Visibility on version 7.1), under <strong>SEO Settings</strong>, then <strong>Search Appearance</strong>, with separate tabs for Home, Pages and Items. The defaults are:</p>
<div class="table-wrap"><table>
<thead><tr><th>Page type</th><th>Default format</th><th>What I usually change</th></tr></thead>
<tbody>
<tr><td>Homepage</td><td>Site title only</td><td>Add what you do and where, e.g. "Bright Plumbing | Emergency Plumber in Leeds"</td></tr>
<tr><td>Pages</td><td>Page SEO title, then site title</td><td>Usually fine, if each page has its own SEO title</td></tr>
<tr><td>Blog posts and products</td><td>Item SEO title, then site title</td><td>Usually fine; check every post has a clear title</td></tr>
</tbody></table></div>
<p>The real problem is usually on individual pages. A page called "Services" with no separate SEO title shows up in Google as "Services" plus your business name, which tells a searcher nothing. Give each important page its own SEO title on its SEO tab, describing the service and location.</p>
<p>Google's guidance backs this up: every page should have a unique, descriptive title, avoid vague labels like "Home", and avoid repeating keywords. There's no fixed character limit, but Google truncates long titles to fit the screen. Squarespace's checklist suggests keeping your site title under 60 characters, which is a sensible target for page titles too.</p>

<h2>3. Blank SEO descriptions</h2>
<p>Every page, blog post, product and event has an SEO description field on its SEO tab. The homepage uses the <strong>SEO site description</strong> under SEO Settings, then Search Appearance, then the Home tab. Squarespace recommends 50 to 300 characters, notes that search engines cut descriptions off at around 160, and caps the field at 400.</p>
<p>If you leave a field blank, search engines pull other text from the page instead: blog posts show their excerpt and products their product description. Google says it only uses your meta description when it describes the page better than the page content alone, so it won't always appear. But a specific, unique description gives you the best chance of controlling that snippet, and Google advises against using the same description across pages. If you don't have time for all of them, Google suggests starting with your homepage and most popular pages.</p>
<p>On version 7.1, Squarespace's <strong>SEO Report</strong> tool scans for missing descriptions and alt text, which makes this a quick job to audit.</p>

<h2>4. Changing URLs without a redirect</h2>
<p>This is the setting that quietly loses rankings during a redesign. Squarespace is clear that changing a page's URL slug does <strong>not</strong> redirect the old address: old links simply hit a 404 page. Any Google ranking or backlinks the old URL had are lost until you add a redirect.</p>
<p>Redirects live in the <strong>Developer tools</strong> panel, under <strong>URL mappings</strong>. Each redirect goes on its own line, old slug first:</p>
<p><code>/plumbing-services -&gt; /emergency-plumber 301</code></p>
<p>A few rules from Squarespace's documentation that trip people up:</p>
<ul>
<li>Use <code>301</code> for permanent moves and <code>302</code> only for temporary ones.</li>
<li>A redirect only works if the old page has been deleted or disabled.</li>
<li>Redirects run top to bottom, so put specific ones above broad ones.</li>
<li>Slugs are forced to lowercase, so old links with capital letters need their own redirect.</li>
<li>You can't redirect from the homepage, image or file URLs.</li>
</ul>
<p>If you've moved from another platform, the old site's URLs almost certainly don't match your new Squarespace ones, so map every old page that had traffic or links.</p>

<h2>5. Random-character slugs and blog URL format</h2>
<p>If you save a blog post or event before giving it a title, Squarespace gives it a slug made of random characters. Squarespace's checklist recommends replacing these with real words. Change them early, because changing a slug on a published post means adding a redirect.</p>
<p>For new posts, set the <strong>Post URL format</strong> in the Blog preferences panel so it includes the post title (<code>%t</code>). The format only applies to posts created after the change; existing posts keep their URLs.</p>

<h2>6. Images without alt text</h2>
<p>Squarespace uses an image's description as its alt text, or the file name if there's no description. That means a photo uploaded as "IMG_4821.jpg" with no description tells search engines and screen readers very little. Squarespace recommends describing each image, using readable file names, keeping images under 500 KB and keeping each page under 5 MB in total.</p>

<h2>7. SSL, domains and Search Console</h2>
<ul>
<li><strong>SSL.</strong> Squarespace includes free SSL certificates but says you need to set SSL to Secure, and that sites without it may rank lower.</li>
<li><strong>Primary domain.</strong> Make sure your custom domain is set as primary. Other custom domains redirect to it, but the built-in <code>.squarespace.com</code> address doesn't.</li>
<li><strong>Google Search Console.</strong> Connect it from the Analytics panel, under <strong>Search keywords</strong>, then <strong>Connect</strong>. Squarespace says keyword data can take 72 hours to appear. It isn't strictly required, since Squarespace maintains your sitemap automatically, but submitting <code>/sitemap.xml</code> in Search Console lets you see which pages Google has indexed and request indexing after big changes.</li>
<li><strong>Bing Webmaster Tools.</strong> Squarespace's checklist recommends verifying here too, to manage your Bing and Yahoo results.</li>
</ul>
<p>One more from the checklist for local businesses: if you have a physical location, add a contact page with your address and a map, and set up a Google Business Profile. My <a href="/blog/local-seo-checklist/">local SEO checklist</a> goes into that in detail.</p>

<h2>A 15-minute Squarespace SEO check</h2>
<ol>
<li>Settings, then Crawlers: make sure "Block search engine crawlers" is unchecked, and decide deliberately about the AI crawler box.</li>
<li>Open <code>/sitemap.xml</code> and confirm every important page is listed.</li>
<li>Check each key page's SEO tab: unique SEO title, unique description, not hidden.</li>
<li>Review your homepage title format and site description.</li>
<li>Run the SEO Report (version 7.1) for missing alt text and descriptions.</li>
<li>Look for random-character slugs and check URL mappings covers any URLs you've changed.</li>
<li>Confirm SSL is Secure and your custom domain is primary.</li>
<li>Connect Search Console and check the pages report for anything not indexed.</li>
</ol>
<p>Fixing settings won't make a thin page rank on its own. Squarespace's own support team says it can't guarantee rankings, and neither can anyone else. But these fixes remove the obstacles, so your content gets a fair chance.</p>

<h2>What to do next</h2>
<p>If you'd rather have someone check this for you, my <a href="/services/seo/">SEO service</a> covers Squarespace set-up, redirects after redesigns and the content that helps pages rank. Or start with a <a href="/#audit">free website audit</a>, and I'll tell you which of these settings are holding your site back.</p>
""",
  "faqs": [
    ("Is Squarespace good for SEO?", "Yes. Squarespace automatically creates a sitemap, clean URLs, structured data and mobile layouts. Most ranking problems on Squarespace come from settings and content, such as hidden pages, blank SEO descriptions and missing redirects, rather than the platform."),
    ("Does Squarespace redirect old URLs automatically when I change a slug?", "No. Squarespace says changing a URL slug doesn't redirect traffic from the old address, so old links show a 404 page. Add a 301 redirect in Developer tools, under URL mappings."),
    ("How long should a Squarespace SEO description be?", "Squarespace recommends 50 to 300 characters and notes that search engines cut descriptions off at around 160 characters. The field's limit is 400 characters."),
    ("Do I need to submit my Squarespace sitemap to Google?", "It isn't required, because Squarespace creates and updates your sitemap automatically at /sitemap.xml. Connecting Google Search Console and submitting it is still worth doing, so you can see which pages are indexed."),
    ("Should I tick 'Block known artificial intelligence crawlers' in Squarespace?", "It's a choice about whether AI companies can crawl your content. It's unchecked by default, and Squarespace warns that blocking AI crawlers might reduce your site traffic and recommends leaving it unchecked if you want to appear in AI-powered search results."),
  ],
  "sources": [
    ("Squarespace Help: SEO checklist", "https://support.squarespace.com/hc/en-us/articles/360002090267-SEO-checklist"),
    ("Squarespace Help: How does Squarespace optimize my site for search results?", "https://support.squarespace.com/hc/en-us/articles/206744067-How-does-Squarespace-optimize-my-site-for-search-results"),
    ("Squarespace Help: Why doesn't my site appear in Google search results?", "https://support.squarespace.com/hc/en-us/articles/205813898-Why-doesn-t-my-site-appear-in-Google-search-results"),
    ("Squarespace Help: Hiding your site from search results", "https://support.squarespace.com/hc/en-us/articles/21829426828045-Hiding-your-site-from-search-results"),
    ("Squarespace Help: Request that AI models exclude your site", "https://support.squarespace.com/hc/en-us/articles/360022347072-Request-that-AI-models-exclude-your-site"),
    ("Squarespace Help: Optimize your site for AI-powered search engines", "https://support.squarespace.com/hc/en-us/articles/38299115788813-Optimize-your-site-for-AI-powered-search-engines"),
    ("Squarespace Help: Change how page titles appear in search engines, browser tabs, and social shares", "https://support.squarespace.com/hc/en-us/articles/205814428-Change-how-page-titles-appear-in-search-engines-browser-tabs-and-social-shares"),
    ("Squarespace Help: Add SEO descriptions to your site, pages, and products", "https://support.squarespace.com/hc/en-us/articles/206016198-Adding-SEO-descriptions"),
    ("Squarespace Help: URL mappings", "https://support.squarespace.com/hc/en-us/articles/205815308-URL-mappings"),
    ("Squarespace Help: URL slugs", "https://support.squarespace.com/hc/en-us/articles/205814578-URL-slugs"),
    ("Squarespace Help: View your site map", "https://support.squarespace.com/hc/en-us/articles/206543547-View-your-site-map"),
    ("Squarespace Help: Setting a primary domain", "https://support.squarespace.com/hc/en-us/articles/205812368-Setting-a-primary-domain"),
    ("Squarespace Help: Verify your site with Google Search Console", "https://support.squarespace.com/hc/en-us/articles/205813918-Verify-your-site-with-Google-Search-Console"),
    ("Google Search Central: Influencing title links in Google Search", "https://developers.google.com/search/docs/appearance/title-link"),
    ("Google Search Central: How to write meta descriptions", "https://developers.google.com/search/docs/appearance/snippet"),
  ],
},
{
  "slug": "show-up-in-ai-search",
  "category": "SEO",
  "date": "2026-12-25",
  "read": "7 min read",
  "title": "How to Show Up in ChatGPT, Gemini and Google AI Overviews as a Small Business",
  "seo_title": "How to Show Up in ChatGPT and AI Overviews | M_Cre8tive",
  "meta": "To appear in ChatGPT, Gemini and AI Overviews: be indexed, don't block AI search crawlers, complete your Business Profile and publish clear, first-hand pages.",
  "summary": "There's no separate trick for AI search. To show up in Google AI Overviews, AI Mode and Gemini, your pages need to be indexed in Google and eligible for a snippet, and your site must not be excluded in Search Console's generative AI setting, which includes sites by default. To show up in ChatGPT search, don't block OpenAI's OAI-SearchBot crawler in robots.txt. After that, the same things that win in ordinary search apply: clear, accurate, first-hand content, a complete Google Business Profile (and Bing Places listing) for local businesses, and real reviews.",
  "body": """
<p>More of my clients are asking the same question: "When someone asks ChatGPT or Google's AI for a business like mine, how do I make sure I'm the one it mentions?" There's a whole new industry selling "AI optimisation" with its own acronyms, and a lot of it is guesswork. The good news is that Google and OpenAI have both published plain guidance on what actually matters, and most of it is work a small business can do itself. Here's what the platforms say, and the order I'd tackle it in.</p>

<h2>Why it's worth paying attention to</h2>
<p>AI answers now sit at the top of many searches, and they change how people click. Pew Research Center analysed the browsing of 900 US adults in March 2025. Of the 68,879 Google searches they made, 18% produced an AI summary. When a summary appeared, people clicked a traditional search result on 8% of visits, compared with 15% when there was no summary, and they clicked a link inside the summary itself on only about 1% of visits.</p>
<p>The lesson for a small business isn't to panic. It's that being one of the few sources the AI names matters more than it used to, because fewer people scroll past the answer to compare options.</p>

<h2>How each AI tool finds businesses</h2>
<p>These tools don't magically "know" your business. When a question needs current or local information, they search the web and summarise what they find. So the first job is making sure they can find you.</p>
<div class="table-wrap"><table>
<thead><tr><th>Tool</th><th>Where its information comes from</th><th>What you need to do</th></tr></thead>
<tbody>
<tr><td>Google AI Overviews and AI Mode</td><td>Google's search index, plus Business Profiles and Merchant Center</td><td>Be indexed and snippet-eligible; stay included in Search Console's generative AI setting</td></tr>
<tr><td>Gemini</td><td>Can be grounded in Google Search, and can show sources</td><td>Same as Google Search</td></tr>
<tr><td>ChatGPT search</td><td>OpenAI's OAI-SearchBot crawler and partner search providers</td><td>Allow OAI-SearchBot in robots.txt</td></tr>
<tr><td>Microsoft Copilot and Bing AI summaries</td><td>Bing's index and Bing Places</td><td>Be indexed in Bing; claim Bing Places for Business</td></tr>
</tbody></table></div>

<h3>Google AI Overviews, AI Mode and Gemini</h3>
<p>Google's guide to its generative AI features, updated in December 2026, is refreshingly direct. To be eligible, a page has to be indexed and eligible to appear in Google Search with a snippet. That's the same bar as normal search. Google also says it uses the same core ranking and quality systems for its AI features, so standard SEO best practice still applies.</p>
<p>There's one newer setting to know about. In Search Console, under Settings, then Search generative AI, site owners can now exclude their site from AI Overviews, AI Mode and AI features in Google Discover. Google says it rolled this control out to all websites worldwide by August 31, 2026, and that "include" is the default. If someone set up your Search Console, it's worth a two-minute check that nobody has switched it to exclude.</p>
<p>Gemini works on the same foundations. Google's developer documentation describes "Grounding with Google Search" as connecting Gemini to real-time web content so it can cite verifiable sources, and the Gemini app shows a Sources button on many answers. If you're visible in Google Search, you're in the pool Gemini draws from.</p>

<h3>ChatGPT</h3>
<p>OpenAI says any public website can appear in ChatGPT search. The one technical requirement is that you don't block its search crawler, <strong>OAI-SearchBot</strong>, in your robots.txt file. OpenAI runs separate bots for separate jobs:</p>
<ul>
<li><strong>OAI-SearchBot</strong> finds sites to show in ChatGPT's search results. Block it and your pages won't appear in ChatGPT search answers.</li>
<li><strong>GPTBot</strong> collects content that may be used to train OpenAI's models. Blocking it is a choice about training, not about search visibility.</li>
<li><strong>ChatGPT-User</strong> visits a page when a user asks ChatGPT to look at something. It doesn't crawl the web automatically.</li>
</ul>
<p>This matters because some website platforms, security plugins and hosting firewalls now block AI bots with a single switch. That can quietly remove you from ChatGPT search while you think you're simply opting out of training. OpenAI says changes to robots.txt take about 24 hours to take effect for search.</p>
<p>ChatGPT's help centre also says it sometimes partners with other search providers, and that on iOS and Android, results for nearby businesses may include a map. That's another reason to keep your listings on the big directories accurate.</p>

<h3>Microsoft Copilot</h3>
<p>Copilot and Bing's AI summaries draw on Bing. Microsoft's advice for being cited includes clear headings, tables and FAQ sections, supporting claims with evidence, keeping content fresh, and, for local businesses, registering with Bing Places for Business so your address, hours and contact details stay current. If you've never set up Bing Webmaster Tools or Bing Places, it's quick to do and covers you here too.</p>

<h2>What doesn't help (despite what you may be sold)</h2>
<p>Google's guide lists several things you <em>don't</em> need for its AI features:</p>
<ul>
<li><strong>llms.txt files or other "AI text files".</strong> Google Search doesn't use them. Google says creating one for other services neither helps nor harms your visibility in Search.</li>
<li><strong>Special schema markup for AI.</strong> Structured data isn't required, and there's no special AI markup. It's still worth using for normal rich results.</li>
<li><strong>Chopping content into tiny "chunks" or rewriting it for machines.</strong> Google says there's no need, and no ideal page length.</li>
<li><strong>Mass-producing pages to target every possible question.</strong> Google warns that creating content mainly to manipulate AI answers violates its scaled content abuse spam policy.</li>
</ul>
<p>Be wary of anyone who guarantees AI mentions. Google is explicit that even meeting every requirement doesn't guarantee your page will be shown, and none of the official guidance from Google or OpenAI involves paying for a place in the answers.</p>

<h2>What does help: a checklist for small businesses</h2>
<h3>1. Check the technical basics</h3>
<ul>
<li>Search Google for <code>site:yourdomain.com</code> to see whether your main pages are indexed, and check the Pages report in Google Search Console.</li>
<li>Open <code>yourdomain.com/robots.txt</code> and make sure it doesn't block Googlebot, Bingbot or OAI-SearchBot.</li>
<li>Check Search Console's Search generative AI setting is on "include".</li>
<li>Make sure there's no <code>noindex</code> or <code>nosnippet</code> tag on pages you want found.</li>
<li>Submit your sitemap to both Google Search Console and Bing Webmaster Tools.</li>
</ul>

<h3>2. Make your local listings complete</h3>
<p>Google's guide says Business Profiles (and Merchant Center, for products) can help your services show up in AI responses as well as normal results. Google's own advice for local ranking comes down to relevance, distance and prominence, and prominence includes your reviews and the links from other websites. Google also states there's no way to pay for a better local ranking. Complete every field, pick accurate categories, add real photos, keep hours current and reply to reviews. Do the same on Bing Places. My <a href="/blog/local-seo-checklist/">local SEO checklist</a> walks through each step.</p>

<h3>3. Write pages that answer real questions clearly</h3>
<p>When an AI tool answers "Who does emergency boiler repairs in Leeds?" or "How much does a bathroom refit cost in Toronto?", it looks for pages that state the answer plainly. Google's guide says unique, first-hand content that's helpful and reliable is likely to matter more over time than any other suggestion. In practice:</p>
<ul>
<li>Give each main service its own page that says what you do, where, for whom and roughly what it costs.</li>
<li>Answer the questions customers actually ask you on the phone, in plain words, near the top of the page.</li>
<li>Add what only you can say: your process, real photos of your work, how long jobs usually take, what's included.</li>
<li>Keep facts accurate and up to date. An AI tool repeating last year's prices or opening hours costs you more than an out-of-date page ever did.</li>
<li>Use clear headings, and a short FAQ section where it genuinely helps the reader.</li>
</ul>

<h3>4. Be mentioned in other places</h3>
<p>AI answers often draw on more than your own site. Pew found that Wikipedia, YouTube and Reddit were among the most frequently cited sources in Google's AI summaries. You don't need to chase those, but being consistently described across trusted places helps: industry directories, local news, trade associations, partner businesses and review platforms. It's the same work that builds prominence for local SEO.</p>

<h2>How to tell if it's working</h2>
<ul>
<li><strong>Google Search Console</strong> now has a Generative AI performance report and an Insights report showing how your content appears in AI Overviews and AI Mode.</li>
<li><strong>Bing Webmaster Tools</strong> has an AI Performance report showing how often your pages are cited in Copilot and Bing's AI summaries, and which phrases led to them.</li>
<li><strong>Google Analytics</strong> can show ChatGPT visits. OpenAI says ChatGPT automatically adds <code>utm_source=chatgpt.com</code> to links it sends people through.</li>
<li><strong>Ask the tools yourself</strong> every month or so: "Who are the best [your service] in [your town]?" Results vary by person and change often, so treat it as a rough check, not a ranking report.</li>
<li><strong>Ask new customers</strong> how they found you. "ChatGPT recommended you" is becoming a real answer.</li>
</ul>

<h2>What to do next</h2>
<p>Most small businesses that don't show up in AI answers have a fixable reason: a blocked crawler, thin service pages, an incomplete Business Profile or no Bing presence at all. If you'd like help, my <a href="/services/seo/">SEO service</a> covers the technical checks, local listings and content together. Or start with a <a href="/#audit">free website audit</a>, and I'll check whether search engines and AI tools can find you and what I'd fix first.</p>
""",
  "faqs": [
    ("How do I get my business recommended by ChatGPT?", "Make sure your robots.txt doesn't block OpenAI's OAI-SearchBot crawler, since OpenAI says any public website can appear in ChatGPT search if it isn't blocked. Then publish clear service pages and keep your business listings accurate. No one can guarantee a recommendation."),
    ("Do I need an llms.txt file to appear in AI Overviews?", "No. Google says its Search features, including AI Overviews and AI Mode, don't use llms.txt or other AI-specific files, and that creating one neither helps nor harms your visibility in Google Search."),
    ("Can I pay to appear in AI Overviews or ChatGPT answers?", "The official guidance from Google and OpenAI doesn't involve paying for a place in these answers, and Google says there's no way to request or pay for a better local ranking. Be cautious of anyone guaranteeing AI mentions."),
    ("Will blocking GPTBot remove me from ChatGPT?", "Not from search. GPTBot collects content that may be used for training, while OAI-SearchBot finds sites for ChatGPT search. Blocking only GPTBot doesn't stop you appearing in ChatGPT search results."),
    ("How can I see if my site appears in AI search?", "Use the Generative AI performance report in Google Search Console, the AI Performance report in Bing Webmaster Tools, and look for visits tagged utm_source=chatgpt.com in Google Analytics."),
  ],
  "sources": [
    ("Google Search Central: Optimizing your website for generative AI features on Google Search", "https://developers.google.com/search/docs/appearance/ai-features"),
    ("Google Search Console Help: Search generative AI control", "https://support.google.com/webmasters/answer/16908024"),
    ("Google Business Profile Help: How to improve your local ranking on Google", "https://support.google.com/business/answer/7091"),
    ("Google AI for Developers: Grounding with Google Search", "https://ai.google.dev/gemini-api/docs/google-search"),
    ("Gemini Apps Help: View related sources from Gemini Apps", "https://support.google.com/gemini/answer/14143489"),
    ("OpenAI: Overview of OpenAI crawlers", "https://developers.openai.com/api/docs/bots"),
    ("OpenAI Help Center: Publishers and developers FAQ", "https://help.openai.com/en/articles/12627856-publishers-and-developers-faq"),
    ("OpenAI Help Center: Searching the web with ChatGPT", "https://help.openai.com/en/articles/9237897-chatgpt-search"),
    ("Bing Webmaster Blog: Introducing AI Performance in Bing Webmaster Tools", "https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview"),
    ("Pew Research Center: Google users are less likely to click on links when an AI summary appears in the results", "https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/"),
  ],
},
{
  "slug": "website-visitors-no-enquiries",
  "category": "Web Design",
  "date": "2026-12-23",
  "read": "7 min read",
  "title": "Why Your Website Gets Visitors but No Enquiries (and How to Fix It)",
  "seo_title": "Website Visitors but No Enquiries? Fix It | M_Cre8tive",
  "meta": "Traffic but no enquiries usually means the wrong visitors, an unclear first screen, a weak call to action or a hard form. How to find which one and fix it.",
  "summary": "When a website gets visitors but no enquiries, the cause is usually one of five things: the traffic is the wrong kind, the first screen doesn't say clearly what you do and for whom, there's no obvious next step, the page gives people too little reason to trust you, or the form is hard to use. Start by checking where visitors come from and how far they get, using Google Search Console and Google Analytics. Then fix the step where most people drop off before spending anything on more traffic.",
  "body": """
<p>It's one of the most common things small business owners tell me: "People are visiting the site, but nobody gets in touch." It's frustrating, because the traffic suggests your marketing is working and yet the phone stays quiet. The good news is that the problem can almost always be traced to a specific step, and most of the fixes cost time rather than money. Here's how to work out where visitors are dropping off, and what to do about each cause.</p>

<h2>First, check the numbers are what you think</h2>
<p>Before changing anything, make sure you're measuring the right things. Two free Google tools cover most of it.</p>
<ul>
<li><strong>Google Search Console</strong> shows how people find you in Google Search. Its Performance report lists clicks (the times someone clicked through to your site from Google), impressions (the times your site appeared in results) and the search queries behind them.</li>
<li><strong>Google Analytics 4 (GA4)</strong> shows what people do once they arrive. Google's own lead-generation guide suggests tracking four steps: visits, form views, form starts and form submissions. GA4 can collect <code>form_start</code> and <code>form_submit</code> events automatically through its "form interactions" enhanced measurement setting.</li>
</ul>
<p>Two practical tips. First, mark your form submission (or a "thank you" page view) as a <strong>key event</strong> in GA4, under Admin, then Key events, so enquiries show up clearly in your reports. Second, check that the tracking actually fires: submit a test enquiry and look for it. In my experience, automatic form tracking doesn't work with every form builder, so a dedicated thank-you page is often the more reliable signal.</p>
<p>Also remember that not every enquiry comes through a form. If people can tap your phone number or open WhatsApp from the site, ask new customers how they found you. A site that "gets no enquiries" sometimes gets several by phone that nobody is counting.</p>

<h2>The five usual causes, and where to look for each</h2>
<p>Once you can see the journey, the step where people disappear tells you what to fix.</p>
<div class="table-wrap"><table>
<thead><tr><th>Where visitors drop off</th><th>Likely cause</th><th>Where to check</th></tr></thead>
<tbody>
<tr><td>They arrive and leave almost straight away</td><td>Wrong traffic, or an unclear first screen</td><td>Search Console queries; GA4 landing pages and engagement</td></tr>
<tr><td>They browse but never reach the contact page or form</td><td>No clear next step</td><td>GA4 funnel: visits to form views</td></tr>
<tr><td>They reach the contact page but don't start the form</td><td>Not enough trust, or the form looks like hard work</td><td>GA4 funnel: form views to form starts</td></tr>
<tr><td>They start the form but don't send it</td><td>Too many fields, errors or a broken form</td><td>GA4 funnel: form starts to form submits</td></tr>
</tbody></table></div>

<h3>1. The traffic is the wrong kind</h3>
<p>Not all visitors are potential customers. Open the Search Console Performance report and look at the queries that bring people in. If a plumber's site gets most of its clicks from a blog post about the history of plumbing, or from searches in a different country, the visitor numbers look healthy but almost none of those people can hire you.</p>
<p>The same applies to paid ads and social media. Broad targeting can bring cheap clicks from people who were never going to buy. Check in GA4 which channels and landing pages produce enquiries, not just visits, and move your effort towards those. If local search is your main source, my <a href="/blog/local-seo-checklist/">local SEO checklist</a> covers how to attract people searching in your area.</p>

<h3>2. The first screen doesn't explain what you do</h3>
<p>People decide very quickly whether a page is worth their time. Nielsen Norman Group, summarising Microsoft Research analysis of over 2 billion page visits, found the first 10 seconds are when visitors are most likely to leave, and its advice is to communicate your value proposition within those 10 seconds. The average page visit in that research lasted a little under a minute.</p>
<p>So the top of your homepage and service pages has to answer three questions straight away:</p>
<ol>
<li><strong>What do you do?</strong> "Emergency boiler repair in Leeds" beats "Excellence in home solutions".</li>
<li><strong>Is it for someone like me?</strong> Mention your area, your type of customer, or both.</li>
<li><strong>What should I do next?</strong> One clear button, such as "Get a free quote" or "Book a call".</li>
</ol>
<p>Read your own first screen on your phone, as a stranger would. If a sliding banner, a vague slogan or a large stock photo is all someone sees before scrolling, that's very likely where you're losing them.</p>

<h3>3. There's no obvious next step</h3>
<p>Many small business sites make visitors hunt for the contact details. The phone number sits in tiny text in the footer, the only call to action is a "Contact" link in the menu, or there are five different buttons competing for attention.</p>
<ul>
<li>Give every important page one main call to action, and repeat it after key sections and at the bottom of the page.</li>
<li>Make your phone number tappable on mobile, and show it near the top if phone calls are how most customers prefer to reach you.</li>
<li>Use button text that says what happens: "Get my free quote" tells people more than "Submit" or "Learn more".</li>
<li>Put a short enquiry form on your main service pages, not only on a separate contact page.</li>
</ul>

<h3>4. Visitors don't trust you enough yet</h3>
<p>Getting in touch with a business you've never heard of feels like a risk. If your site gives people nothing to go on, many will go back to Google and call a competitor whose site does. Things that help:</p>
<ul>
<li><strong>Real reviews</strong>, ideally linked to or pulled from your Google Business Profile, with names where customers have agreed.</li>
<li><strong>Photos of your actual work and team</strong> rather than stock images.</li>
<li><strong>A clear idea of price</strong>, even "projects usually start from…" or what affects the cost. Many owners worry this scares people off, but a vague answer to the most common question often stops people asking at all.</li>
<li><strong>Proof you're real and local</strong>: a business address or service area, years trading, accreditations and a named person behind the business.</li>
</ul>
<p>Also make the content easy to scan. Nielsen Norman Group's eyetracking research shows that when a page is a wall of plain text, people skim it in an F-shaped pattern and miss what's lower down or on the right. Its advice: put the most important points in the first two paragraphs, use clear subheadings that start with the key words, and break details into bullet points.</p>

<h3>5. The form is hard work, or broken</h3>
<p>If GA4 shows plenty of form starts but few submissions, the form is the problem. Google's lead-generation guidance makes the same point: a low share of people submitting after starting can point to too many required questions or errors.</p>
<p>For a sense of scale, Baymard Institute's checkout research found the average online store checkout had 11.3 form fields in 2024, but most sites need only 8. That's for buying online, where people expect to share delivery details. An enquiry form for a service business usually needs far fewer: name, a way to reply (email or phone), and a short message, plus perhaps one question that helps you qualify the lead, such as postcode or type of job.</p>
<p>While you're there, test it properly:</p>
<ul>
<li>Fill it in on your own phone. Check the keyboard switches to numbers for phone fields and that error messages are clear.</li>
<li>Make sure submissions arrive, and don't land in a spam folder. A form that quietly stopped sending months ago is more common than you'd think.</li>
<li>Remove CAPTCHA puzzles if your form tool offers a less intrusive spam filter.</li>
<li>Show a clear confirmation and say when you'll reply.</li>
</ul>

<h2>Don't forget speed and mobile</h2>
<p>A slow or clunky mobile page makes every one of the problems above worse. Run your key pages through Google's free PageSpeed Insights. Where enough real visitors have used your site, it shows field data from Chrome users over the previous 28 days, alongside a lab test that simulates a mid-range phone. Google's Core Web Vitals give "good" targets for real visitors: the main content should load within 2.5 seconds (Largest Contentful Paint), the page should respond to taps within 200 milliseconds (Interaction to Next Paint), and layout shift should stay at 0.1 or below. The most common fixes on small business sites are oversized images, too many plugins or third-party scripts, and heavy sliders or videos at the top of the page.</p>

<h2>Fix in this order</h2>
<ol>
<li>Set up tracking so you can see visits, form views, form starts and submissions.</li>
<li>Test your form and contact options to rule out anything broken.</li>
<li>Rewrite the first screen of your homepage and main service pages.</li>
<li>Add one clear call to action per page and a short form on service pages.</li>
<li>Add reviews, real photos and pricing guidance.</li>
<li>Check what traffic you're attracting, and only then spend more on ads or SEO.</li>
</ol>
<p>Change one or two things at a time, and give each change a few weeks before judging it, so you can tell what actually helped. If your site needs more than a tidy-up, my <a href="/services/web-design/">web design service</a> is built around turning visitors into enquiries.</p>

<h2>What to do next</h2>
<p>If you'd like a second pair of eyes, <a href="/#audit">get a free website audit</a>. I'll record a short video walking through your site the way a new customer would, showing where you're likely losing enquiries and what I'd fix first, whether or not you hire me.</p>
""",
  "faqs": [
    ("Why does my website get traffic but no leads?", "Usually because the traffic isn't the right audience, the page doesn't quickly explain what you do, there's no clear call to action, visitors don't see enough reasons to trust you, or the contact form is hard to use or broken. Tracking each step in Google Analytics shows which one applies."),
    ("How do I track enquiries from my website?", "In Google Analytics 4, track form submissions with the form_submit event or a thank-you page view, and mark it as a key event under Admin, then Key events. Test it with a real submission, and ask callers how they found you, since phone enquiries aren't counted automatically."),
    ("How many fields should a contact form have?", "As few as you need to reply and qualify the enquiry: usually name, email or phone, and a short message, plus perhaps one qualifying question. Baymard Institute found even online checkouts need only about 8 fields, and an enquiry form needs fewer."),
    ("Should I spend more on ads if my website isn't getting enquiries?", "Usually not yet. If visitors already arrive but don't get in touch, more traffic mostly means more people leaving. Fix the page and the form first, then increase spend."),
    ("How quickly will changes to my website improve enquiries?", "Broken forms and missing calls to action can make a difference as soon as they're fixed, while content and SEO changes take longer. Change one or two things at a time and give each a few weeks so you can see what helped."),
  ],
  "sources": [
    ("Nielsen Norman Group: How Long Do Users Stay on Web Pages?", "https://www.nngroup.com/articles/how-long-do-users-stay-on-web-pages/"),
    ("Nielsen Norman Group: F-Shaped Pattern of Reading on the Web", "https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/"),
    ("Baymard Institute: Checkout Optimization: average number of form fields", "https://baymard.com/blog/checkout-flow-average-form-fields"),
    ("Google Analytics Help: How to generate more leads on your website", "https://support.google.com/analytics/answer/12941105"),
    ("Google Analytics Help: How to report on your lead generation form", "https://support.google.com/analytics/answer/12944921"),
    ("Google Analytics Help: How to measure key events", "https://support.google.com/analytics/answer/12946393"),
    ("Google Analytics Help: Enhanced measurement events", "https://support.google.com/analytics/answer/9216061"),
    ("Google Search Console Help: Performance report (Search results)", "https://support.google.com/webmasters/answer/7576553"),
    ("Google for Developers: About PageSpeed Insights", "https://developers.google.com/speed/docs/insights/v5/about"),
    ("web.dev: How the Core Web Vitals metrics thresholds were defined", "https://web.dev/articles/defining-core-web-vitals-thresholds"),
  ],
},
{
  "slug": "how-much-does-seo-cost",
  "category": "SEO",
  "date": "2026-12-18",
  "read": "7 min read",
  "title": "How Much Does SEO Cost for a Small Business?",
  "seo_title": "How Much Does SEO Cost for a Small Business? | M_Cre8tive",
  "meta": "Most SEO providers charge $500 to $2,000 a month, and $500 to $1,000 is the most common range. What the survey data shows and what each price buys.",
  "summary": "Ongoing SEO for a small business typically costs $500 to $2,000 a month from a freelancer or small agency, and $500 to $1,000 a month is the most common range in industry surveys of SEO providers. One-off projects such as an audit or a site clean-up usually cost $500 to $5,000. Expect to wait a few weeks to several months for results, and be wary of anyone who guarantees rankings.",
  "body": """
<p>"How much should I be paying for SEO?" is a fair question, because quotes are all over the place. One company offers $99 a month, another asks for $3,000, and both promise to get you to the top of Google. The price depends on how competitive your market is, how much work your site needs and who does the work. Here is what the survey data actually shows, what each price level buys, and how to tell a fair quote from a poor one.</p>

<h2>What small businesses actually pay for SEO</h2>
<p>Two of the larger industry surveys give a useful picture. Ahrefs polled 439 SEO providers (published December 2023, updated 2024), and SE Ranking surveyed 260 agencies, most of them small teams of under 10 people.</p>
<div class="table-wrap"><table>
<thead><tr><th>Pricing model</th><th>What the surveys found</th></tr></thead>
<tbody>
<tr><td>Monthly retainer (most common)</td><td>Most common range $500 to $1,000 a month in both surveys. In SE Ranking's survey, 64% of agencies charge under $1,000 a month.</td></tr>
<tr><td>Average monthly retainer by provider</td><td>Freelancers about $1,349, agencies about $3,209, consultancies about $3,250 (Ahrefs)</td></tr>
<tr><td>Local SEO retainer</td><td>About $1,557 a month on average, versus about $3,474 for providers working on national or worldwide campaigns (Ahrefs)</td></tr>
<tr><td>One-off project</td><td>66% of agencies charge $500 to $2,000 per project (SE Ranking). Ahrefs' most common project range was $2,501 to $5,000.</td></tr>
<tr><td>Hourly</td><td>45% of agencies charge $50 to $100 an hour (SE Ranking)</td></tr>
</tbody></table></div>
<p>Where you are matters too. In SE Ranking's data, 22% of agencies in the US and Canada charge over $2,000 a month, compared with 9% in Europe (which includes the UK). Experience also shows up in the price: in Ahrefs' survey, providers with two years or less of experience averaged about $1,541 a month, while those with 5 to 10 years averaged about $3,648.</p>
<p>A note on the numbers: these are averages across hundreds of providers, so they're a guide to the going rate, not a price list. SE Ranking notes its sample may not be large enough for statistical significance, and both surveys mostly reflect what providers charge rather than what every business pays.</p>

<h2>What you get at each price level</h2>
<h3>Under $300 a month</h3>
<p>At this level there is very little skilled time in the budget. If an hourly rate of $50 to $100 is typical, $300 buys three to six hours a month. That can be enough for basic Google Business Profile updates and a short report, but not for writing new pages, fixing technical problems or earning links. Very cheap "packages" sold by email are where Google's own warnings apply most (more on that below).</p>
<h3>$500 to $1,500 a month</h3>
<p>This is the realistic range for most local service businesses: a plumber, dentist, salon, accountant or contractor competing in one town or region. A good provider at this level should handle your Google Business Profile, on-page fixes, a small number of new or improved service pages each month, local citations and a clear monthly report. If you're working through my <a href="/blog/local-seo-checklist/">local SEO checklist</a>, this is the kind of budget that gets it done steadily.</p>
<h3>$1,500 to $5,000+ a month</h3>
<p>This is for businesses competing nationally or online, in crowded markets, or with large sites. The extra money goes into more content, link building outreach, technical monitoring and strategy time. A local business rarely needs to start here.</p>
<h3>One-off audit or project</h3>
<p>If you want to do the work yourself, or you're not ready for a monthly commitment, a one-off audit is a sensible first step. A good audit gives you a prioritised list of what to fix and why. Google's own guidance says a good audit should come with realistic estimates of the improvement and the work involved.</p>

<h2>Why SEO quotes vary so much</h2>
<ul>
<li><strong>Competition.</strong> Ranking for "roofer in a small town" takes far less work than "personal injury lawyer in Chicago".</li>
<li><strong>The state of your website.</strong> A slow site with thin pages and technical errors needs fixing before ongoing work pays off.</li>
<li><strong>Local or national.</strong> Ahrefs' data shows national and worldwide campaigns cost more than double local ones on average.</li>
<li><strong>Who does the work.</strong> Freelancers tend to charge less than agencies because they have lower overheads, though you depend on one person.</li>
<li><strong>What is included.</strong> Content writing and link building are the most time-consuming parts. A quote that includes four new pages a month isn't comparable with one that includes none.</li>
</ul>

<h2>What you can do yourself for free (or nearly)</h2>
<p>Before paying anyone, cover the basics that cost nothing but time:</p>
<ul>
<li><strong>Set up Google Search Console.</strong> It's a free service from Google that shows which searches bring people to your site and flags problems Google finds.</li>
<li><strong>Complete your Google Business Profile</strong> with the right primary category, services, hours and photos, and ask happy customers for reviews.</li>
<li><strong>Give each main service its own page</strong> that says clearly what you do, where, and how to get in touch.</li>
</ul>
<p>Paid SEO tools are optional for a small business. For context, Semrush's entry-level SEO plan is listed at $139 a month when billed monthly. That's worth it for an agency managing many sites, but most local businesses get more from spending the same money on better content or a professional audit.</p>

<h2>How long before SEO pays off?</h2>
<p>Google's SEO Starter Guide says some changes "might take effect in a few hours, others could take several months," and suggests waiting a few weeks before judging whether a change helped. In practice, plan to give ongoing SEO at least a few months before deciding whether it's working, and judge it on enquiries and booked customers, not rankings alone. If you need leads this month, paid ads are the faster route; I compare the options in <a href="/blog/google-ads-vs-meta-ads/">Google Ads vs Meta Ads</a>.</p>

<h2>Red flags when you're buying SEO</h2>
<p>Google publishes guidance on hiring an SEO, and it's worth reading before you sign anything. The main warning signs it lists:</p>
<ol>
<li><strong>Guaranteed rankings.</strong> Google says plainly: "No one can guarantee a #1 ranking on Google."</li>
<li><strong>A "special relationship" with Google</strong> or a promise of "priority submit". Neither exists.</li>
<li><strong>Secrecy about what they'll change on your site.</strong> Deceptive tactics done in your name can get your site removed from Google's index, and it's your business that pays for it.</li>
<li><strong>Cold emails</strong> offering SEO out of the blue. Google tells site owners to be wary of these.</li>
<li><strong>Talk of submitting your site to thousands of search engines</strong> or link schemes.</li>
</ol>
<p>Google's guide also suggests good questions to ask: can they show examples of their work, do they follow Google Search Essentials, what results do they expect and in what timeframe, and how will they measure success. During an audit, only give an SEO read access to your Search Console, not full control.</p>
<p>One newer point: some providers now sell "AEO" or "GEO" services for showing up in AI search. Google's hiring guide says to check that this kind of advice lines up with Google's official guidance on generative AI features, rather than taking it on trust.</p>

<h2>How to budget for SEO</h2>
<p>A simple way to set a budget is to work back from what a customer is worth. If an average job brings you $1,500 in profit and SEO at $750 a month brings in one extra customer a month, it has paid for itself twice over. If a customer is worth $100, you'd need many more enquiries to justify the same spend, and doing the basics yourself may make more sense.</p>
<p>My own advice for most local service businesses: start with an audit, fix the biggest problems, then commit to a modest monthly plan for at least six months with clear reporting on enquiries. You can see what my SEO packages include on the <a href="/pricing/">pricing page</a>.</p>

<h2>What to do next</h2>
<p>If you're not sure whether your site needs SEO help, or which kind, start with a look at where you stand. <a href="/#audit">Get a free website audit</a> and I'll send you a short video showing what's holding your site back in Google and what I'd fix first, whether or not you hire me.</p>
""",
  "faqs": [
    ("How much does SEO cost per month for a small business?", "Typically $500 to $2,000 a month, and $500 to $1,000 is the most common range in surveys of SEO providers by Ahrefs and SE Ranking. Agencies average more than freelancers, and national campaigns cost more than local ones."),
    ("Is $500 a month enough for SEO?", "For a local service business in a moderately competitive area, $500 a month can cover steady, useful work such as Google Business Profile management, on-page fixes and some new content. In very competitive markets or for national rankings, it usually isn't enough."),
    ("Can I do SEO myself instead of paying someone?", "Yes, the basics are free: set up Google Search Console, complete your Google Business Profile, collect reviews and give each service its own clear page. Many owners start this way and pay for an audit when they want a prioritised plan."),
    ("How long does SEO take to work?", "Google says some changes can take effect in hours and others can take several months. Plan to give ongoing SEO a few months before judging it, and measure enquiries, not just rankings."),
    ("Should I trust an SEO company that guarantees first place on Google?", "No. Google's own guidance says no one can guarantee a #1 ranking, and tells site owners to find someone else if an SEO makes that promise."),
  ],
  "sources": [
    ("Ahrefs: SEO Pricing: How Much Does SEO Cost? 439 People Polled", "https://ahrefs.com/blog/seo-pricing/"),
    ("SE Ranking: SEO pricing survey insights", "https://seranking.com/blog/seo-pricing/"),
    ("Google Search Central: Do you need an SEO?", "https://developers.google.com/search/docs/fundamentals/do-i-need-seo"),
    ("Google Search Central: SEO Starter Guide", "https://developers.google.com/search/docs/fundamentals/seo-starter-guide"),
    ("Google Search Console Help: About Search Console", "https://support.google.com/webmasters/answer/9128668"),
    ("Semrush: SEO pricing plans", "https://www.semrush.com/pricing/seo/"),
  ],
},
{
  "slug": "google-ads-vs-meta-ads",
  "category": "Paid Ads",
  "date": "2026-12-14",
  "read": "8 min read",
  "title": "Google Ads vs Meta Ads for Small Businesses: Which Should You Start With?",
  "seo_title": "Google Ads vs Meta Ads for Small Business | M_Cre8tive",
  "meta": "Start with Google Ads if people already search for what you sell; start with Meta Ads if they don't. Costs, budgets and a simple way to decide.",
  "summary": "Start with Google Ads if customers already search for your service, because you reach them at the moment they want to buy. Start with Meta Ads (Facebook and Instagram) if people don't search for what you sell yet, or if your offer sells on looks. Meta leads cost far less on average (about $27 vs about $70 on Google), but Google leads usually arrive with clearer intent.",
  "body": """
<p>"Should I run Google Ads or Facebook ads?" is the question I hear most from small business owners who are ready to pay for leads. The honest answer is that they do different jobs. Google catches people who are already looking. Meta (Facebook and Instagram) puts your offer in front of people who weren't looking yet. Pick the one that matches how your customers buy, prove it works, then add the other.</p>

<h2>The core difference: demand capture vs demand creation</h2>
<p><strong>Google Search ads</strong> appear when someone types a search like "emergency plumber near me" or "Squarespace web designer". You pay when they click. Because they asked for it, the click usually comes with real buying intent.</p>
<p><strong>Meta ads</strong> appear in Facebook and Instagram feeds, Stories and Reels, based on who people are and what they're interested in, not what they're searching for. You're interrupting their scrolling, so the ad has to earn attention. In return, clicks and leads are much cheaper, and you can reach people before they ever think to search.</p>

<h2>What each one costs in 2026</h2>
<p>These are industry averages from WordStream by LocaliQ's benchmark reports for US campaigns. Your own numbers will depend on your market, your offer and your landing page, so treat them as a starting point, not a promise.</p>
<div class="table-wrap"><table>
<thead><tr><th></th><th>Google Search ads</th><th>Meta lead ads</th></tr></thead>
<tbody>
<tr><td>Average cost per click</td><td>$5.42</td><td>$1.80</td></tr>
<tr><td>Average conversion rate</td><td>8.18%</td><td>8.54%</td></tr>
<tr><td>Average cost per lead</td><td>about $70</td><td>$27.39</td></tr>
</tbody></table></div>
<p>The gap changes a lot by industry. A few examples from the same reports:</p>
<div class="table-wrap"><table>
<thead><tr><th>Industry</th><th>Google cost per lead</th><th>Meta cost per lead</th></tr></thead>
<tbody>
<tr><td>Home and home improvement</td><td>$90.92</td><td>$42.95</td></tr>
<tr><td>Dentists and dental services</td><td>$72.97</td><td>$61.56</td></tr>
<tr><td>Health and fitness</td><td>$67.36</td><td>$27.11</td></tr>
<tr><td>Real estate</td><td>$102.51</td><td>$13.74</td></tr>
<tr><td>Beauty and personal care</td><td>$39.25</td><td>$50.91</td></tr>
</tbody></table></div>
<p>Notice that Meta isn't always cheaper: beauty businesses paid less per lead on Google. And a cheap lead isn't a good lead if it never books. Meta's instant lead forms make it very easy to submit details, which keeps cost per lead low but also lets in more people who were only half interested. Judge both platforms on cost per <em>customer</em>, not cost per lead.</p>

<h2>Start with Google Ads if…</h2>
<ul>
<li><strong>People already search for your service.</strong> Plumbers, dentists, lawyers, accountants, roofers, web designers: if customers type it into Google when they need it, you want to be there.</li>
<li><strong>The need is urgent.</strong> Nobody scrolls Instagram hoping to discover a locksmith. They search.</li>
<li><strong>Each customer is worth a lot.</strong> A $70 lead is cheap if a job is worth $2,000.</li>
<li><strong>You serve a local area.</strong> Google lets you target by location tightly, and if you're a local service business you may also qualify for <a href="https://support.google.com/localservices/answer/6224841" target="_blank" rel="noopener">Local Services Ads</a>, which show above regular search ads and charge per lead instead of per click.</li>
</ul>

<h2>Start with Meta Ads if…</h2>
<ul>
<li><strong>People don't search for what you sell yet.</strong> A new product, a new kind of service, or something people buy on impulse.</li>
<li><strong>Your offer sells on looks.</strong> Food, fashion, beauty, interiors, events and fitness transformations do well in a visual feed.</li>
<li><strong>Your customer is easy to describe</strong> by age, location, life stage or interests (new parents, homeowners, gym-goers), even if they aren't searching.</li>
<li><strong>You have a strong offer.</strong> A free consultation, a first-visit discount or a useful guide gives scrollers a reason to stop.</li>
</ul>

<h2>How much budget do you need?</h2>
<p><strong>Google:</strong> you set an average daily budget. On busy days Google can spend up to twice that amount, but over a month you won't be charged more than 30.4 times your daily budget. A simple way to size it is to work backwards from leads: if your industry's cost per lead is around $70 and you want 10 leads a month to judge results, plan for roughly $700 a month in ad spend.</p>
<p><strong>Meta:</strong> the platform minimums are tiny (from about $1 a day, and about $5 a day when optimising for conversions), but those budgets won't teach you much. Meta's system learns best once an ad set gets around 50 results in a week. Most small businesses won't reach that at first, and that's fine, but expect results to swing more from week to week while it learns. In practice I'd plan at least $15 to $30 a day for a lead campaign so you get enough data to make decisions within a month.</p>
<p>Whichever you choose, give it at least four to six weeks before you judge it, and don't change everything every few days.</p>

<h2>The mistakes that waste most small business ad budgets</h2>
<ol>
<li><strong>Sending ads to the homepage.</strong> Send people to a page about exactly what the ad promised, with one clear next step.</li>
<li><strong>No conversion tracking.</strong> If Google or Meta can't see which clicks became enquiries, they can't optimise and you can't tell what's working. Set up tracking before you spend.</li>
<li><strong>Broad Google keywords with no negative keywords.</strong> "Web design" alone attracts students and job seekers. Add negatives like "jobs", "course" and "free".</li>
<li><strong>Boosting posts instead of running real campaigns on Meta.</strong> The Boost button is quick but gives you far less control over the goal and audience.</li>
<li><strong>Slow follow-up.</strong> Leads go cold fast. Reply within minutes during business hours, or set up an automatic reply that books them in.</li>
</ol>

<h2>So which should you start with?</h2>
<p>If customers search for what you do, start with Google Search ads and send them to a focused landing page. If they don't, or if your offer is visual, start with Meta lead or traffic campaigns built around a clear offer. Once one platform is bringing in customers at a cost you're happy with, add the other: many businesses use Meta to create interest and Google to catch those people when they search later.</p>
<p>If you'd like help choosing or setting this up, take a look at my <a href="/services/paid-ads/">Google and Meta ads management</a>. Not sure your website is ready for paid traffic? <a href="/#audit">Get a free website audit</a> and I'll send you a short video showing what to fix before you spend a dollar on ads.</p>
""",
  "faqs": [
    ("Is Google Ads or Facebook Ads better for a small business?", "Neither is better for everyone. Google Ads suits businesses people already search for, especially local and urgent services. Meta Ads suits visual products, new offers and businesses whose customers aren't searching yet."),
    ("Are Facebook ads cheaper than Google Ads?", "Usually per click and per lead. WordStream by LocaliQ's latest benchmarks show an average Meta lead ad cost per lead of $27.39 against about $70 on Google Search, but Google leads often have stronger buying intent, so compare cost per customer."),
    ("How much should a small business spend on Google Ads per month?", "Work backwards from your cost per lead. If leads in your industry cost around $70 and you want at least 10 a month to judge results, budget roughly $700 a month in ad spend, plus any management fee."),
    ("Can I run Google Ads and Meta Ads at the same time?", "Yes, and many businesses do once one platform is working. Meta can build awareness and interest, and Google can capture those people when they search for you later."),
    ("How long before I know if my ads are working?", "Give a new campaign four to six weeks with stable settings and working conversion tracking. Judge it on enquiries and booked customers, not clicks or likes."),
  ],
  "sources": [
    ("WordStream by LocaliQ: Search advertising benchmarks", "https://localiq.com/blog/search-advertising-benchmarks/"),
    ("Search Engine Land: Google Ads costs keep rising, but conversion rates improved", "https://searchengineland.com/google-ads-costs-keep-rising-but-conversion-rates-improved-in-2025-451167"),
    ("WordStream: Facebook ads benchmarks 2026", "https://www.wordstream.com/blog/facebook-ads-benchmarks-2026"),
    ("Google Ads Help: About spending limits", "https://support.google.com/google-ads/answer/10486637"),
    ("Google Local Services Ads Help: How leads work", "https://support.google.com/localservices/answer/7195435"),
    ("Meta Business Help Center: About the learning phase", "https://www.facebook.com/business/help/112167992830700"),
  ],
},
{
  "slug": "small-business-website-cost",
  "category": "Web Design",
  "date": "2026-12-07",
  "read": "8 min read",
  "title": "How Much Does a Small Business Website Cost in 2026?",
  "seo_title": "Small Business Website Cost in 2026 | M_Cre8tive",
  "meta": "Most small business websites cost $1,500 to $5,000 with a freelancer or studio. See 2026 price ranges, ongoing costs and how to avoid overpaying.",
  "summary": "Most small service businesses spend between $1,500 and $5,000 on a professionally built website. A do-it-yourself site on a builder costs a few hundred dollars a year, freelancers charge roughly $500 to $10,000, and agencies usually start around $3,000. On top of the build, budget for yearly running costs: a platform plan or hosting, a domain and some maintenance.",
  "body": """
<h2>Website cost at a glance</h2>
<p>The price of a website depends mostly on who builds it and how much custom work it needs. These are typical 2026 ranges for a small business site:</p>
<div class="table-wrap"><table>
<thead><tr><th>Option</th><th>Typical cost</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>Do it yourself on a website builder</td><td>About $230–$1,200 a year in plan fees</td><td>Brand-new businesses with more time than budget</td></tr>
<tr><td>Freelance web designer</td><td>$500–$10,000+ one time</td><td>Most small service businesses</td></tr>
<tr><td>Small studio</td><td>$1,000–$8,000 one time</td><td>Businesses wanting custom design and strategy</td></tr>
<tr><td>Agency</td><td>$3,000–$30,000+ one time</td><td>Larger sites, complex features, bigger teams</td></tr>
<tr><td>Large ecommerce or custom build</td><td>$10,000–$50,000+</td><td>Big online stores and web applications</td></tr>
</tbody></table></div>
<p>The builder figure uses Squarespace's current plans, which run from $19 to $99 a month on annual billing. The other ranges come from published 2026 pricing surveys listed in the sources at the end of this article.</p>
<p>For most small service businesses, such as cleaners, consultants, clinics, salons and contractors, the realistic budget for a professional site is <strong>$1,500 to $5,000</strong>. Spend much less and you are usually paying for a lightly edited template. Spend much more and you should be getting custom features, large amounts of content or ongoing marketing.</p>

<h2>What actually drives the price</h2>
<ul>
<li><strong>Number of pages.</strong> A 5-page site (home, services, about, contact, one landing page) costs far less than a 20-page site with a page for every service and location.</li>
<li><strong>Custom design or template.</strong> Adapting a good template is quicker. A design built around your brand and customers takes longer, and usually converts better.</li>
<li><strong>Copywriting.</strong> If the designer writes your content, expect to pay more. Good copy is often the single biggest factor in whether visitors get in touch.</li>
<li><strong>Online store.</strong> Selling products adds product setup, payments, shipping and tax settings.</li>
<li><strong>Integrations.</strong> Booking systems, CRMs, email marketing, live chat and payment gateways each add setup time.</li>
<li><strong>SEO setup.</strong> Page titles, descriptions, structured data, speed work and analytics should be included. Ask, because some cheap quotes leave them out.</li>
</ul>

<h2>The ongoing costs people forget</h2>
<p>A website is not a one-time purchase. Plan for these yearly costs:</p>
<ul>
<li><strong>Platform plan or hosting.</strong> Squarespace costs $19–$99 a month on annual billing, depending on the plan. A WordPress site needs hosting instead, which typically runs about $40–$150 a year for a small business on shared hosting, more for faster managed hosting.</li>
<li><strong>Domain name.</strong> Usually around $12–$25 a year. Squarespace includes the first year free on annual plans.</li>
<li><strong>Premium themes, plugins and apps.</strong> Common on WordPress; often $0–$300 a year.</li>
<li><strong>Maintenance.</strong> Updates, backups, small edits and security checks. Some owners do this themselves; others pay a monthly care plan.</li>
<li><strong>Email.</strong> A professional address such as you@yourbusiness.com is usually a small monthly fee per user.</li>
</ul>

<h2>Cheap website vs. a website that pays for itself</h2>
<p>The real question is not what a website costs, but what it brings in. A $600 site that never generates an enquiry is more expensive than a $3,000 site that wins two new clients a month. When comparing quotes, ask what the designer does to turn visitors into enquiries: clear calls to action, fast loading, trust signals such as reviews, and tracking so you can see what is working.</p>

<h2>How to avoid overpaying</h2>
<ol>
<li><strong>Write down what the site must do.</strong> List your pages, features and the one action you want visitors to take.</li>
<li><strong>Ask for a fixed, written quote</strong> that lists pages, revisions and what is not included.</li>
<li><strong>Check the portfolio</strong> for sites similar to yours, and ask whether past clients got enquiries after launch.</li>
<li><strong>Make sure you own everything:</strong> the domain, the website account and your content should be in your name.</li>
<li><strong>Ask about SEO and speed</strong> before you sign, not after launch.</li>
<li><strong>Budget for year two.</strong> Add platform, domain and maintenance costs to the build price.</li>
</ol>

<h2>What M_Cre8tive charges</h2>
<p>To keep things transparent, here are our starting prices. Every project gets a fixed written quote after a free call.</p>
<ul>
<li><strong>Starter, from $1,200:</strong> up to 5 pages, mobile-ready design, contact form and basic SEO. Usually 2–3 weeks.</li>
<li><strong>Growth, from $2,500:</strong> up to 10 pages, custom design, blog, full on-page SEO and booking or CRM integration.</li>
<li><strong>Premium, from $4,500:</strong> 15+ pages or an online store, custom features and copywriting included.</li>
</ul>
<p>You choose the platform: WordPress, Squarespace, Shopify or custom code. Not sure which? Read our <a href="/blog/squarespace-vs-wordpress/">Squarespace vs WordPress comparison</a>, or see the full details on the <a href="/services/web-design/">web design service page</a>.</p>
""",
  "faqs": [
    ("How much should a small business pay for a website?", "Most small service businesses pay between $1,500 and $5,000 for a professionally built website from a freelancer or small studio. Simple template sites can cost less, and large or ecommerce sites can cost $10,000 or more."),
    ("What are the monthly costs of a business website?", "Expect a platform plan or hosting fee, a domain, and optional maintenance. On Squarespace, plans cost $19 to $99 a month on annual billing. A WordPress site needs hosting, typically about $40 to $150 a year for a small site, plus a domain of around $12 to $25 a year."),
    ("Is it cheaper to build a website yourself?", "Building it yourself on a website builder costs only the plan fee, but takes time, and the result depends on your design and copywriting skills. Many businesses start with a DIY site and hire a professional once they need it to bring in leads."),
    ("How long does it take to build a small business website?", "A professionally built 5-page website usually takes 2 to 3 weeks. Larger sites with 10 or more pages typically take 4 to 6 weeks, depending on how quickly content and feedback arrive."),
  ],
  "sources": [
    ("Squarespace pricing (official)", "https://www.squarespace.com/pricing"),
    ("WebFX: How much does a website cost in 2026", "https://www.webfx.com/web-design/pricing/Website-Costs/"),
    ("SleekSky: How much should a small business website cost in 2026", "https://dev.to/sleeksky/how-much-should-a-small-business-website-cost-in-2026-ofn"),
    ("FormGrid: How much does a small business website cost in 2026", "https://dev.to/allenarduino/how-much-does-a-small-business-website-cost-in-2026-2i0k"),
    ("WebsiteSetup: Small business website costs 2026", "https://websitesetup.org/website-cost/amp"),
  ],
},
{
  "slug": "squarespace-vs-wordpress",
  "category": "Web Design",
  "date": "2026-12-07",
  "read": "8 min read",
  "title": "Squarespace vs WordPress for Small Businesses: Which Should You Choose in 2026?",
  "seo_title": "Squarespace vs WordPress for Small Business (2026)",
  "meta": "Squarespace is easier and all-in-one; WordPress is more flexible and scalable. Compare costs, SEO, design and upkeep to choose the right platform.",
  "summary": "Choose Squarespace if you want a polished website that is easy to update, with hosting, security and updates handled for you, and you do not need unusual features. Choose WordPress if you plan to publish a lot of content, need custom functionality or want full control over hosting and code. Both can rank well on Google when they are set up properly.",
  "body": """
<h2>The short version</h2>
<p>I have built websites on both platforms for more than five years, and the right choice depends far more on your business than on which platform is "better". Squarespace is an all-in-one product: you pay one subscription and get hosting, design tools, security and support. WordPress is free, open-source software that you install on hosting you choose, then extend with themes and plugins.</p>

<h2>Side-by-side comparison</h2>
<div class="table-wrap"><table>
<thead><tr><th></th><th>Squarespace</th><th>WordPress (self-hosted)</th></tr></thead>
<tbody>
<tr><td>Cost to run</td><td>$19–$99/month on annual billing, hosting included</td><td>Software is free; hosting roughly $40–$150/year for a small site, plus premium themes or plugins</td></tr>
<tr><td>Ease of editing</td><td>Very easy drag-and-drop editing</td><td>Easy with a good page builder, but more settings to learn</td></tr>
<tr><td>Design</td><td>Polished templates; customisable with CSS</td><td>Unlimited, depending on theme and developer</td></tr>
<tr><td>Maintenance</td><td>Updates and security handled by Squarespace</td><td>You (or your developer) update core, themes and plugins</td></tr>
<tr><td>SEO</td><td>Solid built-in tools for titles, descriptions, sitemaps and speed</td><td>Full control with plugins such as Rank Math or Yoast</td></tr>
<tr><td>Online store</td><td>Built into every current plan</td><td>Usually via WooCommerce</td></tr>
<tr><td>Scaling and custom features</td><td>Limited to what the platform offers</td><td>Almost anything can be added</td></tr>
<tr><td>Who controls hosting</td><td>Squarespace</td><td>You choose and can move hosts</td></tr>
</tbody></table></div>

<h2>What each one really costs</h2>
<p>Squarespace currently has four plans. On annual billing they cost $19 (Basic), $29 (Core), $49 (Plus) and $99 (Advanced) a month; monthly billing costs more, from $25 to $139. Basic charges a 2% transaction fee on online store sales, while Core and above do not. Annual plans include a free domain for the first year.</p>
<p>WordPress itself is free, but a working site needs hosting and a domain. Shared hosting for a small business site typically costs around $40–$150 a year, and a domain about $12–$25 a year. Many sites also use a premium theme or paid plugins. WordPress can be cheaper to run, but you should budget time or money for updates and security.</p>

<h2>When Squarespace is the better choice</h2>
<ul>
<li>You want to update text, images and blog posts yourself without technical help.</li>
<li>Your site is mainly a brochure, portfolio, booking or small store website.</li>
<li>You would rather not think about hosting, plugin updates or security patches.</li>
<li>Design matters to your brand, and you want it to look premium quickly.</li>
</ul>

<h2>When WordPress is the better choice</h2>
<ul>
<li>You plan to publish a lot of content, such as a large blog, resource library or many location pages.</li>
<li>You need custom features, membership logic, complex forms or integrations Squarespace does not support.</li>
<li>You want full control over hosting, code and site speed.</li>
<li>You expect the site to grow into something larger over the next few years.</li>
</ul>

<h2>What about SEO?</h2>
<p>Both platforms can rank well. Rankings depend much more on your content, page structure, speed, reviews and links than on the platform. Squarespace covers the essentials out of the box. WordPress gives an experienced developer more control, which helps on larger, content-heavy sites. On either platform, set up page titles and descriptions, a clear page for each service, fast images and Google Search Console.</p>

<h2>Can you switch later?</h2>
<p>Yes, but it takes work. Pages, images and blog posts can be moved, though designs need rebuilding and every old address needs a redirect to protect your Google rankings. It is cheaper to choose well at the start, which is why we discuss your two- to three-year plans before recommending a platform.</p>

<h2>My recommendation</h2>
<p>For most small service businesses that want a beautiful site they can manage themselves, Squarespace is the faster, lower-maintenance choice. For businesses that will rely heavily on content marketing or need custom functionality, WordPress is worth the extra setup. If you are unsure, <a href="/#audit">request a free audit</a> and I will recommend the right platform for your goals. You can also see our <a href="/services/web-design/">website packages and prices</a>.</p>
""",
  "faqs": [
    ("Is Squarespace or WordPress better for SEO?", "Both can rank well on Google. Squarespace includes the essential SEO tools by default, while WordPress offers more control through plugins, which helps on large, content-heavy sites. Content quality, page structure, speed and reviews matter more than the platform."),
    ("Is WordPress cheaper than Squarespace?", "WordPress software is free, and small-business hosting typically costs about $40 to $150 a year, which can be cheaper than Squarespace's $19 to $99 a month on annual billing. However, WordPress needs regular updates and security care, which costs time or money."),
    ("Which is easier for a small business owner to update?", "Squarespace is generally easier, because its drag-and-drop editor, hosting and updates are all in one place. WordPress is also manageable with a good page builder, but has more settings to learn."),
    ("Can I move my website from Squarespace to WordPress?", "Yes. Content can be migrated, but the design must be rebuilt and old page addresses should be redirected so you keep your Google rankings."),
  ],
  "sources": [
    ("Squarespace pricing (official)", "https://www.squarespace.com/pricing"),
    ("WebsiteSetup: Small business website costs 2026", "https://websitesetup.org/website-cost/amp"),
  ],
},
{
  "slug": "local-seo-checklist",
  "category": "SEO",
  "date": "2026-12-07",
  "read": "9 min read",
  "title": "The Local SEO Checklist for Service Businesses (2026)",
  "seo_title": "Local SEO Checklist for Service Businesses (2026)",
  "meta": "A practical 2026 local SEO checklist: Google Business Profile, reviews, citations, service pages and schema to help your business show up in local results.",
  "summary": "To rank in local Google results, focus on your Google Business Profile first, especially the primary category, then build a steady flow of reviews, keep your name, address and phone number consistent everywhere, and give every service and area its own clear page on your website. Google ranks local results on relevance, distance and prominence, and you can improve two of the three.",
  "body": """
<h2>How Google decides local rankings</h2>
<p>Google ranks local businesses on three things: <strong>proximity</strong> (how close you are to the searcher), <strong>relevance</strong> (how well your business matches the search) and <strong>prominence</strong> (how well known and trusted you are). You cannot move closer to every customer, but you can improve relevance and prominence, and that is what this checklist covers.</p>
<p>Industry research gives a sense of what matters most. BrightLocal's grouping of expert surveys estimates that, for the map results, Google Business Profile signals carry about 32% of the weight, reviews about 20% and on-page website signals about 15%. In Whitespark's 2026 survey of local SEO experts, your primary Google Business Profile category was ranked the single most important of 187 factors.</p>

<h2>1. Google Business Profile</h2>
<ul class="check">
<li>Claim and verify your profile at business.google.com.</li>
<li>Choose the most accurate <strong>primary category</strong>. This is the most important local ranking factor, so match it to what customers search for (for example "Plumber", not "Home services").</li>
<li>Add relevant secondary categories, but only ones that genuinely describe your services.</li>
<li>Fill in every field: services with descriptions, service areas, opening hours, phone, website and business description.</li>
<li>Upload real photos of your work, team and premises, and add new ones regularly.</li>
<li>Post updates, offers or project photos every week or two.</li>
<li>Answer the questions people ask on your profile.</li>
</ul>

<h2>2. Reviews</h2>
<ul class="check">
<li>Ask every happy customer for a Google review, ideally within a day of finishing the job. A short text or email with your direct review link works best.</li>
<li>Aim for a steady flow rather than a burst. Recent reviews matter.</li>
<li>Encourage customers to mention the service they received. A Search Atlas analysis of more than 3,000 Google Business Profiles found that among top-10 local results, review count and keywords in review text were strong differentiators.</li>
<li>Reply to every review, positive or negative, politely and specifically.</li>
<li>Never buy reviews or offer rewards for them. It breaks Google's rules and can get reviews removed.</li>
</ul>

<h2>3. Consistent business details (NAP and citations)</h2>
<ul class="check">
<li>Use exactly the same <strong>name, address and phone number</strong> on your website, Google profile, social media and directories.</li>
<li>List your business on the main directories for your country, such as Bing Places, Apple Business Connect, Yelp and Facebook, plus industry-specific directories.</li>
<li>Fix old or duplicate listings with outdated addresses or phone numbers.</li>
<li>Get mentioned on local "best of" lists, chamber of commerce sites and supplier pages. These mentions increasingly influence AI search results too.</li>
</ul>

<h2>4. Your website</h2>
<ul class="check">
<li>Give each main service its own page, with the service and location in the page title and main heading.</li>
<li>If you serve several towns, create genuinely useful area pages, not copies with the town name swapped.</li>
<li>Show your phone number and a clear call to action at the top of every page.</li>
<li>Add LocalBusiness structured data (schema) with your name, address, phone, hours and service area.</li>
<li>Embed your Google map and link to your Google Business Profile.</li>
<li>Show reviews and real project photos on your pages.</li>
<li>Make sure the site loads fast on mobile, where most local searches happen.</li>
<li>Answer common questions in an FAQ section, which also helps AI assistants quote you.</li>
</ul>

<h2>5. Local links and mentions</h2>
<ul class="check">
<li>Sponsor a local team, charity or event and ask for a link from their website.</li>
<li>Partner with businesses that serve the same customers (for example, a builder and an electrician).</li>
<li>Share useful local knowledge with local news sites and blogs.</li>
</ul>

<h2>6. Track your results</h2>
<ul class="check">
<li>Connect Google Search Console and Google Analytics 4 to your website.</li>
<li>Track calls, form submissions and direction requests from your Google Business Profile.</li>
<li>Check your rankings for your main "service + area" searches each month.</li>
<li>Ask ChatGPT and Perplexity which businesses they recommend for your service in your area, and see whether you appear.</li>
</ul>

<h2>How long does local SEO take?</h2>
<p>Profile and website fixes can show results within a few weeks, especially in less competitive areas. Building reviews, citations and links is ongoing work, and most businesses see steady gains over three to six months.</p>

<h2>Want help?</h2>
<p>Our <a href="/services/seo/">Local SEO plan</a> covers Google Business Profile management, on-page optimisation, citations and content for $450 a month, and every client gets a monthly plain-English report. Not sure where you stand? <a href="/#audit">Get a free SEO audit</a>.</p>
""",
  "faqs": [
    ("What is the most important local SEO ranking factor?", "Expert surveys rank the primary category on your Google Business Profile as the most important factor, with proximity to the searcher and keywords in the business name close behind. Reviews and on-page website signals also carry significant weight."),
    ("How do I get my business in the Google map results?", "Claim and verify your Google Business Profile, choose the most accurate primary category, complete every field, add photos, collect reviews regularly and keep your name, address and phone number consistent across the web."),
    ("Do reviews help local SEO?", "Yes. Review count, recency and the words customers use in reviews all help, and research suggests reviews become stronger differentiators among the top local results."),
    ("How long does local SEO take to work?", "Quick fixes to your profile and website can help within a few weeks, while reviews, citations and links build results over three to six months."),
  ],
  "sources": [
    ("BrightLocal: Google's local algorithm and ranking factors", "https://www.brightlocal.com/learn/google-local-algorithm/"),
    ("Whitespark: 2026 Local Search Ranking Factors", "https://whitespark.ca/local-search-ranking-factors/"),
    ("Search Engine Journal: Review signals gain influence in top local rankings", "https://www.searchenginejournal.com/review-signals-gain-influence-in-top-google-local-rankings/527878/"),
    ("StoreRocket: Local SEO ranking factors", "https://storerocket.io/learn/local-seo-ranking-factors"),
  ],
},
]
