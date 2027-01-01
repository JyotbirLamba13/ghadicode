# Ghadicode

The home for Indian watch brands - <!--brands-->38<!--/brands--> of them, and <!--watches-->217<!--/watches--> watches, in one place.

**[ghadicode.com](https://ghadicode.com)**

[![Ghadicode home page](docs/screenshot.png)](https://ghadicode.com)

I bought my first watch at 11, from a mall. Years later I found plenty of great Indian watch brands, each with its own story, but no single place where they all lived together. So I built one.

*Ghadi* is Hindi for watch, and *code* because I like decoding things - from a movement to a dial to the story behind a brand.

## What you'll find

- **Watches by story:** Browse by heritage theme, brand or founder, not just by spec sheet
- **Prices and stock:** What it costs, whether you can buy it today, and a link straight to the maker's own store
- **The Journal:** <!--stories-->75<!--/stories--> stories so far, from buying guides to brand profiles

It's free. No affiliate income, and no brand pays to be listed. We're clocking 5k MAU as of Jan '27.

## The Sunday agent

Prices change, watches sell out and new brands keep launching. Checking all of it by hand every week wasn't going to last, so an AI agent does the rounds:

1. **Scripts go first:** They read the brand stores and update the prices and stock that are clear
2. **The agent takes the tricky ones:** Dead links, confusing prices, new watches and new brands. Every change needs a source it actually opened
3. **Checks run on everything:** If something fails, it doesn't go live
4. **I get a Slack message:** Simple updates go live on their own, judgement calls wait till Monday so I can step in, and anything odd waits for me

## House rules

- **Never make up a spec:** If the brand doesn't state it, we leave it out
- **In stock comes first:** Nobody wants to fall for a watch they can't buy
- **Write it down:** Changes get a short note on what went wrong and what else we considered

## Built with

Next.js and TypeScript on Vercel, GitHub Actions for the Sunday run, Claude for the agent, and Slack for approvals.

The code is private, so this page is the tour. Its brand, watch and story counts refresh from the live site every week (last checked <!--checked-->January 2027<!--/checked-->). Spotted a wrong price or a brand we've missed? [Open an issue](https://github.com/JyotbirLamba13/ghadicode/issues) and I'll have a look.
