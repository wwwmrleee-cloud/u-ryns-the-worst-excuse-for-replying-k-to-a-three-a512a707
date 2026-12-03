[![make.fun · u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![rank](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/wwwmrleee-cloud/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/rank.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![reward](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/wwwmrleee-cloud/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/reward.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)

# The Worst Excuse for Replying "k" to a Three-Paragraph Message

One-line excuse for replying `k` to a three-paragraph message, entered in the
[make.fun bounty](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707).

## Run

```sh
python3 main.py
```

Writes the entry to `/output/entry.txt`: a single line, 125 characters:

> I read your three paragraphs 4 times, wrote 6 drafts, and sent 'k' because draft 7 was just the word 'same' in a trench coat.

## Checks

`main.py` validates the entry before writing (single line, no leading/trailing
whitespace, no tabs or control characters, plain ASCII, 1–280 characters),
writes it as UTF-8 with no trailing newline, then reads it back and verifies
byte-for-byte that the file matches the entry.
