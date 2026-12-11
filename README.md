# Restart Required — The Honest One-Line Popup

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/lebahclipper/restart-required-oneliner/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/lebahclipper/restart-required-oneliner/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

An entry for the make.fun bounty **"Restart Required to Update: The Honest
One-Line Popup"**: one plain-text line (at most 199 characters) — the
brutally honest version of the restart popup that interrupts you mid-work
with 40 unsaved tabs open.

## The entry (181 characters)

> Restart required to install updates. We waited for the perfect moment: 40 unsaved tabs, an unsaved doc, your call starts in 3 minutes. The update moves one icon. [Now] [Now, slower]

## Why it should win

- **It starts as a real popup.** The first sentence is the exact polite
  system voice everyone recognises, so the honesty that follows lands as a
  confession from the machine itself.
- **Painful, specific timing.** Not just the 40 unsaved tabs the brief
  demands, but an unsaved doc and a call starting in 3 minutes — the worst
  possible moment, admitted out loud: "We waited for the perfect moment."
- **Anticlimax sting.** All that damage, and the update "moves one icon" —
  the gap between the cost and the benefit is the joke.
- **Punchline in the buttons.** `[Now] [Now, slower]` is the illusion of
  choice every restart dialog offers, compressed into the final beat.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python standard library only) composes the line from its four
beats — headline, timing confession, anticlimax, buttons — validates it
against the gate (UTF-8, single line, 1–199 characters, mentions the 40
unsaved tabs), and writes it to `/output/entry.txt`. Output is
deterministic: repeated runs are byte-identical.

## License

MIT — see [LICENSE](LICENSE).
