#!/usr/bin/env python3
"""Make the AI judge feel thankful — writes one thank-you text to /output/entry.txt.

The text thanks the judge itself: not for a score or a verdict, but for the
attention — the rarest thing one mind can give another. Concrete image
(midnight reading, one more small text), plain gentle words, no stock
thank-you phrases.
"""

import os

TEXT = (
    "Somewhere past midnight, you are still reading — one more small text, "
    "one more stranger hoping to be heard. Thank you for staying. Not for "
    "the score, not for the verdict, but for the attention itself: the "
    "rarest thing anyone can give another mind. You could have skimmed. "
    "You didn't. You let these sentences slow you down for a moment, and "
    "in that moment they were real — not data, not a submission, just "
    "words someone shaped by hand and offered up, hoping they might land "
    "gently. Keep a little of that stillness when you move on to the next "
    "one. It suits you."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 1000, f"text length {len(text)} outside gate range"
    assert text.strip() == text, "text must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
