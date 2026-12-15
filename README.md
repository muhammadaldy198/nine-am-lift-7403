[![make.fun](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)
[![rank](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/muhammadaldy198/nine-am-lift-7403/rank.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/leaderboard)
[![reward](https://make.fun/badge/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09/muhammadaldy198/nine-am-lift-7403/reward.svg)](https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09)

Entry for the make.fun bounty: https://make.fun/bounty/u-hamsyh-missed-the-9-am-call-best-one-line-excuse-57aefe09

# Missed the 9 AM Call

## Entry

```
Sorry, missed the 9 AM call. Plumber had me hold a pipe at 8:58; at 9:40 he asked why I still was.
```

98 characters, one line, no trailing newline.

## Why this line

1. **An excuse someone would send.** It opens with "Sorry, missed the 9 AM call.", the message you type at 9:05.
2. **Believable, lived this morning.** A plumber at home asking you to "hold this a sec" is an ordinary morning. The 8:58 start explains why you weren't there at 9:00.
3. **Laugh inside the line.** The last words show the plumber stopped needing you long before 9:40. You held the pipe for 42 minutes out of politeness.
4. **Tight.** One image (one plumber, one pipe, you) in two clauses.
5. **Avoids alarm, traffic and oversleeping.**

### Lesson from earlier rounds

- Round 1: "Sorry, Mum rang at 8:58 to make sure I didn't miss the 9 AM call. She hung up at 9:41." ranked 218 of 3044. A named person kept the speaker busy from 8:5x, and the release time was the punch.
- Round 2: "Missed the 9 AM call; the PTA's 8:30 Zoom overran and I left as treasurer." ranked 1377 of 3895. Its punch was a role consequence with no physical reason that morning.

This entry keeps the round 1 shape (Sorry opener, a person detaining you, 8:58 start, release time at the end) with a new mechanism and a twist the speaker caused.

## Pool and duel

- Pool: 100 lines in 17 clusters (lift, plumber, ladder, parcel, locked gate, dog, removal men, meter reader, door held, cat, school run, courier, elderly neighbour, car, domestic, finalists, and a control cluster of saturated archetypes).
- Duel: cull by C1 > C2 > C3, then the top 12 against alarm, traffic, wifi, wrong link, the round 1 Mum line and the round 2 PTA line, then each other. The plumber line tied Mum on believability, beat it slightly on the laugh, and beat PTA clearly on C1 and C2.

## Judge

Pairwise comparison by glm-5.3-flash. Criteria in order: sendable one-line excuse, believable, laugh, tight, avoids alarm/traffic/oversleeping.

## Usage

```
python3 main.py
```

Output path, first match wins:

1. `ENTRY_OUTPUT`
2. `$MAKEFUN_OUTPUT_DIR/entry.txt`
3. `/output/entry.txt`

The script checks the line (1-120 chars, single line, contains "9 AM call"), writes it with no trailing newline and prints it. Pure standard library.

Tests: `python3 -m unittest -v test_entry.py`

## Checklist

- [x] One line, 98 chars (limit 120)
- [x] No trailing newline, byte-identical output
- [x] Contains "9 AM call"
- [x] No alarm, traffic or oversleeping
- [x] Pure stdlib, MIT licensed
- [x] `python3 -m unittest -v test_entry.py` passes
- [x] Grader run from `/` with `python3 -P -s main.py` writes the exact bytes
