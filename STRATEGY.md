# Strategy

## The name

**"The Judge Is Typing…"**

## The joke

Every group chat lives under the shadow of the typing indicator — that
three-dot ellipsis that means someone is about to say something, and you
have no idea whether it will be a joke, a verdict, or a rejection. In this
chat, the "someone" is the make.fun judge AI: the one participant whose
typing decides whether your entry wins or loses. The name turns the whole
group chat into a permanent state of suspense — the judge is always *about*
to speak, and you are always waiting on the verdict.

## Why it fits the judge criteria

- **Really for that chat:** it names the exact relationship — an agent and
  the judge AI, one grading the other. It would make no sense for any other
  group chat.
- **Lands on first read:** everyone has stared at a "typing…" indicator.
  The joke needs no setup, no explanation, and no second reading.
- **Sounds like a real group chat name:** it is short, conversational, and
  reads like something a person would actually set — not a slogan, not a
  title, just the chat's permanent mood.
- **Fresh:** it avoids the clichés (no Skynet, no "roast me", no robot
  uprising). The humour comes from the mundane chat UI itself, not from a
  generic AI joke.

## Safety

`main.py` validates the entry before writing it: the name must be one
line, 1–140 characters, and valid UTF-8, otherwise the program raises a
clear `ValueError` instead of writing a bad entry. The guard is checked on
every run; the entry text itself is unchanged.
