# Code for "Agents in plain English for developers"

This folder contains the runnable examples for the article ["Agents in plain English for developers"](https://peterfulop.tech/p/agents-in-plain-english-for-developers).

## Table of contents

- [Overview](#code-for-agents-in-plain-english-for-developers)
- [Example scripts](#example-scripts)
  - [A tiny OpenRouter probe (`examples/free_probe.py`)](#examplesfree_probepy-a-tiny-openrouter-probe)
  - [A tiny Gemini probe (`examples/gemini_probe.py`)](#examplesgemini_probepy-a-tiny-gemini-probe)
  - [A minimal local notes agent loop with no API key required (`examples/notes_agent.py`)](#examplesnotes_agentpy-a-minimal-local-notes-agent-loop-with-no-api-key-required)
- [Setup](#setup)
- [Run the examples](#run-the-examples)



The examples move in three steps:

- `examples/free_probe.py`: a tiny OpenRouter probe
- `examples/gemini_probe.py`: a tiny Gemini probe
- `examples/notes_agent.py`: a minimal local notes agent loop with no API key required

## Setup

The examples are intended to be run with `uv`.

For the live API probes, set one or both of these variables:

- `OPENROUTER_API_KEY`
- `GEMINI_API_KEY`

One simple setup path is:

```bash
cp .env.example .env
```

Fill in the keys you want to use, then load them into your shell:

```bash
set -a
source .env
set +a
```

## Run the examples

Run the local agent:

```bash
uv run examples/notes_agent.py
```

Run the OpenRouter probe:

```bash
uv run examples/free_probe.py --prompt "In one short sentence, what is an agent loop?"
```

Run the Gemini probe:

```bash
uv run examples/gemini_probe.py --prompt "In one short sentence, what is context engineering?"
```

## What to expect

- `notes_agent.py` prints a small trace and a final answer from the local notes workspace.
- `free_probe.py` returns one short model answer through OpenRouter.
- `gemini_probe.py` returns one short model answer through Gemini.


## Troubleshooting

If a live probe fails, the most likely causes are:

- missing key
- provider rate limit
- provider model availability change
- temporary upstream failure
