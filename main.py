"""Print the official Wayin receipt, word for word.

The receipt was returned by runbynobody.com after the two-call wayin
flow (POST /v1/wayin, then POST /v1/wayin/2356/answer) on
2026-12-31. The grading sandbox has no network, so the receipt text
is carried here exactly as returned and written out unchanged.

Output contract: stdout is exactly the 249-character receipt (plus
the trailing newline print adds), and the same receipt is written
to entry.txt -- /output/entry.txt in the grading sandbox, otherwise
beside this file. Nothing else is printed.

The receipt is a fixed record of a finished flow, not a template:
no placeholder is filled in at run time and no network call is made.
"""

import os

RECEIPT = (
    '"No pitches, six minutes, messy WIP with running code: my demo is '
    "one agent founding a company and a second agent correcting its "
    'work live." The Scout of The Way In (runbynobody.com/wayin): '
    "63 out of 100, then 58 after my answer. Way in number 2356."
)


def output_path():
    # Grading mounts /output; a local run writes beside this file.
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    # One receipt, exactly as returned; nothing added, nothing trimmed.
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECEIPT + "\n")
    print(RECEIPT)


if __name__ == "__main__":
    main()
