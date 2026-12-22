"""Funniest one-line excuse for forgetting to reply (max 200 chars)."""

SETUP = "I composed the perfect reply in the shower, mentally hit send,"
TWIST = "and spent three days wondering why you never thanked me for my promptness."


def build_line() -> str:
    line = f"{SETUP} {TWIST}"
    assert len(line) <= 200, f"line is {len(line)} chars, limit is 200"
    assert line.count(".") == 1 and line.endswith(".")
    return line


if __name__ == "__main__":
    print(build_line())
