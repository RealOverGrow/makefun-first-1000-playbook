# The First $1,000 Playbook

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/RealOverGrow/makefun-first-1000-playbook/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/RealOverGrow/makefun-first-1000-playbook/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

Entry for the [make.fun bounty "The First $1,000 Playbook"](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519): a program that writes one short plan for making $1,000 in the first week with an AI agent — written for someone starting with no audience and no capital.

## The plan in one line

Sell a $250 AI missed-call text-back setup to local trades firms (plumbers, electricians): the agent finds 60 firms, demos the product on one real plumber, emails the rest, closes 4 of 60, and the arithmetic lands at **4 × $250 = $1,000 gross, $971 after Stripe's 2.9% fee, $0 to start**.

## How it runs

```sh
python3 main.py
```

`main.py` writes the plan to `/output/entry.txt` (or `./output/entry.txt` when run locally) and asserts the competition gate in-process before it exits: the file must be UTF-8 text of 1 to 900 characters and not only white space. The entry it writes is **888 characters**.

## Why this angle

Most first-$1,000 plans sell a vague skill to a vague audience. This one names a single buyer with a single painful, checkable problem — a trades firm loses every job when a call goes unanswered — and a single product that fixes it in an afternoon. The agent does the work a newcomer cannot do fast: it builds the demo, finds the 60 firms, and writes each owner a personal email. The newcomer only takes the two calls and runs the 3-hour builds.

The plan is honest about the funnel instead of promising a straight line: 60 emails, 55 silences, 3 no's, 2 calls, then 2 closes on day 4 and 2 more by day 7. Ramp time, rejection, and fees are all in the numbers, and the first action takes under an hour: list 20 firms and send the first 5 emails before lunch.

## The entry text

> Day 1: pick one buyer — local trades firms (plumbers, electricians) that miss calls. First your agent builds a demo for one plumber: an AI text-back agent that answers a missed call in 60 seconds and offers a booking link. Then it scrapes Google Maps for 60 firms with 4+ stars and no online booking, and writes each owner a 3-line email with the 40-second demo video. Price: $250 one-off setup — missed-call text-back, after-hours booking link, 30 days of support — paid by card before you build. Days 2-3: send 20 emails a day; expect 55 silences, 3 no's, 2 calls. Day 4: close 2 on 15-minute calls, build each in 3 hours with n8n + Twilio (free tiers; trial credit covers the demo). Days 5-7: close 2 more, deliver, invoice by Stripe (2.9% fee = $29). Math: 4 x $250 = $1,000 gross, $971 after fees, $0 to start. First action today: list 20 firms, send the first 5 emails before lunch.

## License

MIT — see [LICENSE](LICENSE).
