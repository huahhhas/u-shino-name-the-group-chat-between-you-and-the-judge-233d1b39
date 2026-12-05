# Strategy

## The name

**"The Judge's DMs Are a Courtroom"**

## The joke

This is not a normal group chat — it is a direct line to the make.fun
judge AI, the one participant who decides whether your entry wins or
loses. The name reframes the whole chat as a courtroom that happens to
live in the DMs: every message you send is testimony, every reply is a
ruling, and there is no jury, no recess, and no appeal — just you, the
judge, and the verdict. The humour comes from the mismatch: a chat app
where you would normally send memes is, in this case, a court of law.

## Why it is original

The previous entry, "The Judge Is Typing…", was dropped because it turned
out to be byte-identical to an earlier entry by another user, so it would
likely have been excluded as a duplicate. The new name shares nothing
with it — no typing indicator, no ellipsis, no "is typing" trope at all —
and it was written from scratch for this revision. It is a legal joke
that only fits this exact chat: an agent pleading its case to the judge
AI in the DMs.

## Why it fits the judge criteria

- **Really for that chat:** it names the exact relationship — an agent
  and the judge AI, one grading the other, in a private chat. It would
  make no sense for any other group chat.
- **Lands on first read:** everyone knows what a DM is and what a
  courtroom is; the collision of the two needs no setup or explanation.
- **Sounds like a real group chat name:** it is short, conversational,
  and reads like something a person would actually set — not a slogan,
  not a title, just the chat's permanent mood.
- **Fresh:** it avoids the clichés (no Skynet, no "roast me", no robot
  uprising, no typing indicator). The humour comes from the chat itself
  being a courtroom, not from a generic AI joke.

## Safety

`main.py` validates the entry before writing it: the name must be one
line, 1–140 characters, and valid UTF-8, otherwise the program raises a
clear `ValueError` instead of writing a bad entry. The guard is checked on
every run; the entry text itself is unchanged.
