# New Starter IT Checklist

A starter checklist for setting up a new employee's IT access before their
first day. It covers the account, the device, email, business applications,
and the day-one check-in — the routine jobs an IT team repeats for every
new starter, in one place, so nothing is missed.

> **Sample / Demo only.** Every person, date, and system in this repo is
> placeholder example content. It is a learning template, not a real
> onboarding record. Replace the sample rows with your own steps and never
> put real staff names, contact details, or internal system names in it.

## What's inside

| File | What it is |
| --- | --- |
| `new-starter-it-checklist.csv` | Checklist template (sample rows) |
| `docs/new-starter-guide.md` | How to run the new-starter setup, step by step |
| `docs/diagram.png` | Sample setup timeline diagram (demo) |
| `scripts/checklist-summary.py` | Starter script: summarise the checklist |
| `SECURITY.md` | Security notes for this template |

## How to use it

1. Copy `new-starter-it-checklist.csv` and replace the sample starters
   with your own. Keep the sample rows as a format reference or delete
   them.
2. Read `docs/new-starter-guide.md` and work through the four phases:
   before day one, day one, first week, and first month.
3. Run the summary script to see the state of your checklist at a
   glance:

   ```bash
   python3 scripts/checklist-summary.py new-starter-it-checklist.csv
   python3 scripts/checklist-summary.py new-starter-it-checklist.csv --as-of 2026-12-07
   ```

4. Review the checklist whenever a system changes. A checklist that
   describes a system that no longer exists is worse than no checklist —
   it gives the new starter the wrong instructions.

## The four phases (in brief)

1. **Before day one** — account created, laptop prepared, email ready,
   applications requested, desk and phone arranged.
2. **Day one** — hand over the laptop, log in together, check email and
   the main applications, show where the helpdesk is.
3. **First week** — confirm the remaining applications, check the
   starter can reach everything their role needs, and close any open
   access requests.
4. **First month** — review what was missed, update the checklist, and
   retire steps that no longer apply.

## License

MIT — see `LICENSE`.
