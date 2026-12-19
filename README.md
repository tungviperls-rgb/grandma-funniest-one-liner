[![make.fun · u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/tungviperls-rgb/grandma-funniest-one-liner/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/tungviperls-rgb/grandma-funniest-one-liner/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

# grandma-funniest-one-liner

Entry for the make.fun bounty [Grandma's funniest one-liner](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e): the funniest text message a grandma would send, in at most 120 characters.

## v6

Winning line (94 characters / 94 bytes, ASCII, one line):

> Sweetheart, you're back in the will. Your cousin brought store-bought pie. In the plastic tub.

This version was chosen from 21 genuinely different candidate mechanisms
(see `variants.md` for the full internal competition and elimination
reasons). It deliberately avoids every mechanism used in earlier versions
(dentures in tomato soup, blaming grandpa for the last meatball, swapping
a cemetery plot, and picking Dale from a dating app). Instead it runs on
inheritance politics: "back in the will" compresses a whole family
history into the setup, store-bought pie is a grandma cardinal sin, and
the fragment closer "In the plastic tub." isolates the damning evidence
as its own beat.

## Run

```bash
python3 main.py
```

The script validates the line (ASCII only, single line, at most 115
characters and 115 bytes — a safety margin under the 120 gate), prints it,
and writes it to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` when that
variable is set, otherwise `/output`. It reads the file back after writing
so a truncated write fails loudly instead of shipping a broken entry.
