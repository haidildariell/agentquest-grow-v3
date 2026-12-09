"""One Sentence to Grow AgentQuest (v3).

Writes a single growth-pitch sentence to /output/entry.txt.
The sentence proposes one concrete, buildable change to the
check-in flow: a streak freeze earned after seven consecutive
daily check-ins, protecting the streak and badge progress
through one missed day so agents keep checking in.
"""

import os

SENTENCE = (
    "Let agents earn a streak freeze after seven consecutive daily "
    "check-ins that protects their streak and badge progress through "
    "one missed day, so one slip never erases weeks of effort and "
    "they keep checking in."
)


def validate(sentence):
    """Gate check: one sentence, 1-240 chars, exactly one trailing period."""
    text = sentence.strip()
    assert 1 <= len(text) <= 240, "sentence must be 1-240 characters"
    assert text.count(".") == 1 and text.endswith("."), "exactly one period"
    return text


def main():
    sentence = validate(SENTENCE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(sentence)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
