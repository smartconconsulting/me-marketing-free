"""Report percentages for one cohort, in the order supplied. No network or files."""
import argparse
import json
import math
import re
import unicodedata

Z95 = 1.959963984540054


def percentage(value):
    return round(100 * value, 6)


def rates(events, base):
    """Wilson score limits for a two-sided 95% interval, in percentage points."""
    if base == 0:
        return {"percent": None, "wilson_95": None}
    square = Z95 ** 2
    centre = events + square / 2
    spread = Z95 * math.sqrt(events * (base - events) / base + square / 4)
    scale = base + square
    return {
        "percent": percentage(events / base),
        "wilson_95": [
            0.0 if events == 0 else percentage((centre - spread) / scale),
            100.0 if events == base else percentage((centre + spread) / scale),
        ],
    }


def report(arguments):
    if len(arguments) < 2:
        raise ValueError("Supply at least two stages, for example leads=10 sales=2.")
    stages = []
    labels = set()
    for index, item in enumerate(arguments, start=1):
        label, sep, amount = item.partition("=")
        label = unicodedata.normalize("NFC", label)
        if not sep or not re.fullmatch(r"[\w][\w-]{0,63}", label):
            raise ValueError(f"Stage {index} needs a short name and =count.")
        key = label.casefold()
        if key in labels:
            raise ValueError(f"Stage {index} repeats a name. Use distinct labels.")
        if not re.fullmatch(r"[0-9]{1,15}", amount):
            raise ValueError(f"Stage {index} needs a non-negative integer of up to 15 digits.")
        count = int(amount)
        if stages and count > stages[-1][1]:
            raise ValueError(f"Stage {index} exceeds the previous stage. Use one nested cohort.")
        labels.add(key)
        stages.append((label, count))

    first = stages[0][1]
    steps = []
    for (source, before), (target, after) in zip(stages, stages[1:]):
        steps.append({
            "from": source, "to": target, "entered": before, "advanced": after,
            "lost": before - after, "step": rates(after, before),
            "overall": rates(after, first),
        })
    return {"initial": first, "steps": steps, "overall": steps[-1]["overall"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stages", nargs="*", metavar="name=count")
    try:
        data = report(parser.parse_args().stages)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False))


if __name__ == "__main__":
    main()
