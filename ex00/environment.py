
import sys
import time
import math
import random

# Check the season argument
if len(sys.argv) != 2:
    print("Usage: python3 environment.py <season>", file=sys.stderr)
    sys.exit(1)

season = sys.argv[1].lower()

# Temperature range for each season
seasons = {
    "spring": (8, 20),
    "summer": (22, 38),
    "autumn": (10, 24),
    "winter": (-2, 10)
}

# Check if the season is valid
if season not in seasons:
    print("Invalid season. Choose spring, summer, autumn or winter.",
          file=sys.stderr)
    sys.exit(1)

minimum, maximum = seasons[season]

# Simulate temperature continuously
i = 0

while True:
    middle = (minimum + maximum) / 2
    amplitude = (maximum - minimum) / 2

    temperature = middle + amplitude * math.sin(
        2 * math.pi * (i % 48 - 12) / 48
    )

    # Add small random variations
    temperature += random.uniform(-0.5, 0.5)

    # Display temperature
    print(round(temperature, 2), flush=True)

    i += 1

    # Wait one second
    time.sleep(1)
