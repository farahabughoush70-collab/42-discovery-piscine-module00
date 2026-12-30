
import sys

if len(sys.argv) != 3:
    print("Usage: python3 expert_system.py <min_temp> <max_temp>",
          file=sys.stderr)
    sys.exit(1)

try:
    min_temp = float(sys.argv[1])
    max_temp = float(sys.argv[2])
except ValueError:
    print("Error: temperatures must be numbers.", file=sys.stderr)
    sys.exit(1)

if min_temp >= max_temp:
    print("Error: minimum temperature must be lower than maximum.",
          file=sys.stderr)
    sys.exit(1)

indoor_temp = None

for line in sys.stdin:
    try:
        outdoor_temp = float(line.strip())
    except ValueError:
        continue

    if indoor_temp is None:
        indoor_temp = outdoor_temp

    if indoor_temp < min_temp:
        action = "heating"
        indoor_temp += 0.5

    elif indoor_temp > max_temp:
        action = "cooling"
        indoor_temp -= 0.5

    else:
        action = "nothing"

        if indoor_temp < outdoor_temp:
            indoor_temp = min(indoor_temp + 0.25, outdoor_temp)
        elif indoor_temp > outdoor_temp:
            indoor_temp = max(indoor_temp - 0.25, outdoor_temp)

    print(f"{outdoor_temp:.2f} - {action} - {indoor_temp:.2f}",
          flush=True)
