"""긴 경로에서 중요한 구간을 유지해 짧게 표시. / Abbreviate long paths while keeping the most useful segments."""

import argparse
from pathlib import PurePath

def compact(path, max_length=40):
    text = str(path)
    if len(text) <= max_length:
        return text
    parts = list(PurePath(text).parts)
    if len(parts) <= 2:
        return "…" + text[-(max_length - 1):]
    left, right = parts[0], parts[-1]
    index = len(parts) - 2
    while index > 0:
        candidate = str(PurePath(left, "…", *parts[index:]))
        if len(candidate) > max_length:
            break
        right = str(PurePath(*parts[index:]))
        index -= 1
    result = str(PurePath(left, "…", right))
    return result if len(result) <= max_length else "…" + text[-(max_length - 1):]

def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    parser.add_argument("--max", type=int, default=40, dest="maximum")
    args = parser.parse_args(argv)
    print(compact(args.path, args.maximum))

if __name__ == "__main__":
    main()
