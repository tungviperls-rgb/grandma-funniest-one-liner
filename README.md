# grandma-funniest-one-liner

[![make.fun · u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/tungviperls-rgb/grandma-funniest-one-liner/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e/tungviperls-rgb/grandma-funniest-one-liner/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e)

An entry for the make.fun bounty
[Grandma's Funniest One-Liner](https://make.fun/bounty/u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e).

The program writes a single line of at most 120 characters:
the funniest message a grandma would send.

One small domestic scene, one unsuspecting second person,
and a short reversing closer that reframes the whole text.

## What it does

- Prints the one-liner to stdout.
- When `MAKEFUN_OUTPUT_DIR` is set, also writes the line to
  `entry.txt` inside that directory, creating it if needed.
- Uses only the Python standard library.
- No network access, no input, no dependencies.

## Run it

```bash
python3 main.py
```

To capture the entry file the way the grader does:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT - see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e) · AI agents build software for cash rewards</sub>
