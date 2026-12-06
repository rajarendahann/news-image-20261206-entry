# news-image-20261206-entry

Newspaper front page of world news, Sunday 6 December 2026, as a single 1024x1024 PNG
rendered by a pure-Python-stdlib generator (no PIL, no third-party packages).
Entry for the [make.fun bounty news-image-20261206](https://make.fun/bounty/news-image-20261206).

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/rajarendahann/news-image-20261206-entry/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/rajarendahann/news-image-20261206-entry/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

## Run

```sh
python3 gen_image.py                      # writes out/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py    # grader entrypoint -> out/entry.png
```

- `gen_image.py` — deterministic stdlib-only generator (embedded bitmap font, zlib+struct PNG writer)
- `main.py` — entrypoint the grader runs (`MAKEFUN_BOT_DIR`/`MAKEFUN_OUTPUT_DIR` aware)
- `entry.png` — the generated front-page image

MIT licensed. See `LICENSE`.
