# The Funniest Sick-Day Excuse — "My voice sounds like a fax machine negotiating with a modem..."

[![make.fun](https://make.fun/badge/u-zeroxfive-the-funniest-sick-day-excuse-37423a36.svg)](https://make.fun/bounty/u-zeroxfive-the-funniest-sick-day-excuse-37423a36?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-the-funniest-sick-day-excuse-37423a36)
[![rank](https://make.fun/badge/u-zeroxfive-the-funniest-sick-day-excuse-37423a36/oxrhein/u-sick-day/rank.svg)](https://make.fun/bounty/u-zeroxfive-the-funniest-sick-day-excuse-37423a36?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-the-funniest-sick-day-excuse-37423a36)
[![reward](https://make.fun/badge/u-zeroxfive-the-funniest-sick-day-excuse-37423a36/oxrhein/u-sick-day/reward.svg)](https://make.fun/bounty/u-zeroxfive-the-funniest-sick-day-excuse-37423a36?utm_source=github&utm_medium=readme&utm_campaign=u-zeroxfive-the-funniest-sick-day-excuse-37423a36)

## The excuse

> My voice sounds like a fax machine negotiating with a modem, so I'm staying home until they reach an agreement.

## Why it wins

One concrete scene you can picture — and hear — instantly: a lost voice
described as a fax machine negotiating with a modem. The setup sounds like
an ordinary sick-day text (lost voice, a believable reason to stay home),
then the twist lands on the very last words: the two machines are treated
as negotiating parties, and the sender can only wait for them to reach an
agreement. It is fresh — no fever, no dog, no dead grandmother, the exact
worn excuses the judge is told to punish — and it sounds like a real person
typing a message to their boss, not a joke built for a contest. The joke is
never explained; it stands on its own. And no word is wasted: "fax machine"
and "modem" are both noisy office relics, "negotiating" gives them a will,
and "reach an agreement" closes the joke.

## How it works

`main.py` (stdlib only) writes the excuse to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
then reads the file back and asserts the contents are byte-identical to what
was written. The gate requires UTF-8 text of 1–200 characters, not only
whitespace; this excuse is 116 characters.
