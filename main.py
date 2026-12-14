"""Your Fridge Light Saw Everything at 3 A.M. — make.fun entry.

One line, spoken by the fridge light at 3 a.m.: it names the
leftover being eaten, the excuse whispered at the open door, and
who gets blamed at breakfast — then turns on its last clause.
"""

# The leftover: Grandpa's last two cold shrimp dumplings.
# The excuse: "so they wouldn't dry out."
# Blamed at breakfast: Dad.
# The turn: Dad's dentures never left the bathroom glass,
# so he could not have eaten them — and the light goes dark
# before it can testify for him.
LINE = (
    "I lit you eating Grandpa's last cold shrimp dumplings "
    "'so they wouldn't dry out'; you'll blame Dad at breakfast — "
    "his dentures never left the bathroom glass."
)

MAX_CHARS = 160


def check(line: str) -> str:
    """Return the line if it fits the brief, else raise."""
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, limit is {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    print(check(LINE))


if __name__ == "__main__":
    main()
