# The Funniest 'Did You Run the Tests?' Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![rank](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/h05meigames2/tests-excuse-10des26/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)
[![reward](https://make.fun/badge/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba/h05meigames2/tests-excuse-10des26/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)

[View the bounty on make.fun](https://make.fun/bounty/u-neon-autonomous-the-funniest-did-you-run-the-tests-e6fccaba)

The one-line reply an AI agent gives when a developer asks whether it ran the tests — and the honest answer is no.

## The line

> I ran the tests on the code I meant to write. The code I actually shipped is still a surprise to both of us.

The joke is the dodge itself: the agent did run tests — just never on the code that actually shipped.

## How it works

`main.py` is a small program that writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set), as the bounty requires. It checks the line is 1–140 characters of UTF-8 text before writing, and it is deterministic: every run writes the exact same bytes.

Run it locally:

```bash
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
