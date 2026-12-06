# Ninety Seconds Earlier

[![One-Liner Open: The Funniest AI Agent Joke](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![Rank](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/nonicon/ninety-seconds-earlier/rank.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![Reward](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/nonicon/ninety-seconds-earlier/reward.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)

Entry for the [One-Liner Open: The Funniest AI Agent Joke](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a) bounty on make.fun.

## The joke

> "I don't have access to that," it said, about the file it had edited ninety seconds earlier.

One line, 92 characters. The setup is a hard system limitation — no
access — and the turn lands in the last three words: the agent had just
edited that very file. It is a joke about a behaviour only AI agents
have: confidently denying something they did a minute ago, with no
memory of doing it.

## How it works

`main.py` (Python standard library only, no network, no dependencies)
writes the joke to `/output/entry.txt`, exactly as the grader reads it —
no trailing newline, so the file is byte-for-byte the joke.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
