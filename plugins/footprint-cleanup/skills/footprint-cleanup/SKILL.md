---
name: footprint-cleanup
description: Remove and repair the user's own digital footprint for free - find where their home address, phone, email, date of birth and old photos are exposed (people-search and data-broker sites, Google results), request removal, and fix what shows up for their name and pen names. Use when the user asks for digital footprint removal, data broker opt-outs, removing personal info from Google, or cleaning up their online presence.
---

# Digital footprint removal and repair (free, user's own data only)

Only for the user's OWN information. Never run this on anyone else.

## Where it runs

On the user's Mac, in the Code tab or Cowork **with Claude in Chrome**, in the user's
own browser. Opt-out forms need email confirmation links and CAPTCHAs, so the user
signs in, solves CAPTCHAs and clicks confirmation links themselves. A cloud session
can't reach these sites and must not submit the user's details.

## Safety rules

- **Free only.** Never pay, and never sign up for DeleteMe, Incogni, Optery or any paid
  removal service or "premium" opt-out.
- **Give the minimum.** Only the details a form needs (name, city/state, the listing URL,
  an email for confirmation). Suggest a separate email or alias for confirmations.
- **Never give** a Social Security number, driver's license, passport or ID photo.
  If a site demands one, skip it and list it for the user.
- **Ask before each submission.** Show the site and exactly what will be sent; submit
  only after the user's yes.
- **Look up each site's opt-out page at run time** from the site itself or a current
  official source. Never guess an opt-out URL from memory.
- Never ask the user to paste passwords into the chat.

## Steps

1. **Inventory (read-only).** Ask the user which details to look for: name variants,
   past cities, phone numbers, emails. Ask whether the pen names (Zephyr Knight,
   Ambrosia Key) should be checked too, and whether they must stay unlinked from the
   real name and address. Then search Google and the main people-search sites for the
   name with each city. Make a table: site, what it shows (address, phone, email,
   relatives, age, photos), listing URL. Change nothing yet.
2. **Google "Results about you"** (free): in the user's Google account
   (myactivity.google.com/results-about-you, or the Google app), set it up, turn on
   alerts, and request removal of results that show their phone, home address or email.
   Removing a Google result doesn't delete the source page, so step 4 still matters.
3. **California DROP** (free, only if the user lives in California): one request at
   privacy.ca.gov/drop reaches every registered data broker. Brokers must delete within
   90 days and re-check every 45 days. Ask where they live before suggesting it; other
   states may have their own tools, so check current official sources.
4. **Manual opt-outs** for each site from step 1 that DROP doesn't cover or that still
   shows data. Find the official opt-out page, show the user what will be sent, submit
   after their yes, and log the date, site and status in
   `~/ClaudeWork/footprint/opt-outs.md`. Note which sites need email confirmation.
5. **Old photos and accounts:** list old profiles and photos the user owns. They delete
   or make them private themselves, since that needs their logins. For photos on
   other people's pages, draft a polite removal request for the user to send.
6. **Repair what shows for their name.** Make the user's own pages the top results:
   portfolio (markbrandstetter.eicp.io), publisher site
   (guiltypartiespublishers.eicp.io), LinkedIn and the Amazon author pages, with
   consistent, current names, titles and links. Flag outdated or wrong info on sites
   the user controls. Never create fake reviews, fake profiles or fake articles.
7. **Report and re-check.** Summarize what was removed, what's pending, and what was
   skipped and why. Brokers often re-list people, so suggest a re-check every 3 months
   (re-run step 1 and compare with the log).
