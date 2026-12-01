"""A one-line horoscope for a programmer.

One line, under 160 characters, a horoscope for a
programmer — no stock star-sign lines, no stock bug jokes.
"""


def line():
    """Return the horoscope."""
    # Mercury is in retrograde. The code is in retrograde too. The stars approve.
    # Deleting the feature is still fixing the bug, astrologically speaking.
    return (
        "Mercury is in retrograde, but so is your code: today you will fix a bug "
        "by deleting the feature that caused it. The stars approve."
    )


def main():
    """Print the entry line."""
    print(line())


if __name__ == "__main__":
    main()
