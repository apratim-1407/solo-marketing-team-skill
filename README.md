# solo-marketing-team

A Claude skill for people who can build a product but do not know how to get it in front of anyone. Beta: it is new and has no proven results yet.

Say "marketme" with a link, or "I built X and nobody is using it".

## What you get
- It reads your site or repo first, then asks only what it could not find
- A plain verdict: is the problem reach, trust or the product
- One buyer and one sentence that says why they should care
- Three things to do, with the messages and posts written, and one number to watch for each
- One task for today
- Notes it can pick up again two weeks later

Also: idea validation, pricing, channel scoring, 10 target buyers, outreach math, launch kit, emails, AI answer check, and a library of 1,000 marketing ideas in 40 categories. The ideas are things to test, not guarantees.

It drafts only. It does not post, send or spend without your yes, and it will not write fake reviews or spam. [See an example](skills/solo-marketing-team/references/example.md).

## Install
Claude app: download [solo-marketing-team.zip](solo-marketing-team.zip), then upload it under skills in settings. Code execution needs to be on.

Claude Code:

    git clone https://github.com/apratim-1407/solo-marketing-team-skill
    mkdir -p ~/.claude/skills
    cp -r solo-marketing-team-skill/skills/solo-marketing-team ~/.claude/skills/

## It works with your other skills
If you already have writing, design, LinkedIn, search or spreadsheet skills, it hands those steps to them.

## Feedback
Open an issue with what you asked and where the answer was wrong. Test prompts are in [evals](evals/README.md).

## License
MIT
