#!/usr/bin/env python3
"""Turn word timings into recipe captions.

Input is the `words` text of a vidIQ transcribe_media line, e.g.
  "0.00 Mafia 0.30 only 0.66 had 1.90 stay 2.50-3.82 invisible."
Each word follows the second it starts at; "a-b" also gives its end.

  python3 words2captions.py WORDS.txt --clip-start 0 --at 4.2 --from 0 --to 9.3 \
      --max-words 3 --style sub --emph invisible=200,130,255 --emph forever=255,70,70

--clip-start/--at map clip time to output time: out = word - from + at.
Prints a JSON list to paste into a recipe's "captions".
"""
import argparse
import json
import re
import sys

TOK = re.compile(r"(\d+(?:\.\d+)?)(?:-(\d+(?:\.\d+)?))?\s+(\S+)")


def parse(text):
    words = []
    for m in TOK.finditer(text):
        s = float(m.group(1))
        e = float(m.group(2)) if m.group(2) else None
        words.append([s, e, m.group(3)])
    for i, w in enumerate(words):  # a word ends where the next starts
        if w[1] is None:
            w[1] = words[i + 1][0] if i + 1 < len(words) else w[0] + 0.4
    return words


def chunk(words, max_words=3, max_chars=16, gap=0.35):
    out, cur = [], []
    for w in words:
        if cur:
            text = " ".join(x[2] for x in cur + [w])
            pause = w[0] - cur[-1][1]
            ends = cur[-1][2][-1] in ".,?!"
            if len(cur) >= max_words or len(text) > max_chars or pause > gap or ends:
                out.append(cur)
                cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    # glue a lone short word ("it", "had") onto the chunk before it
    merged = []
    for c in out:
        if merged and len(c) == 1 and len(c[0][2].strip(".,?!")) <= 4:
            prev = merged[-1]
            text = " ".join(x[2] for x in prev + c)
            if c[0][0] - prev[-1][1] <= gap and len(text) <= max_chars + 4:
                prev.extend(c)
                continue
        merged.append(c)
    return merged


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("words", help="file with the words text ('-' for stdin)")
    ap.add_argument("--from", dest="t_from", type=float, default=0.0)
    ap.add_argument("--to", dest="t_to", type=float, default=1e9)
    ap.add_argument("--at", type=float, default=0.0, help="output time of --from")
    ap.add_argument("--max-words", type=int, default=3)
    ap.add_argument("--max-chars", type=int, default=16)
    ap.add_argument("--style", default="sub")
    ap.add_argument("--emph", action="append", default=[], help="word=r,g,b")
    a = ap.parse_args()
    text = sys.stdin.read() if a.words == "-" else open(a.words).read()
    emph = {}
    for e in a.emph:
        k, v = e.split("=")
        emph[k.lower()] = [int(x) for x in v.split(",")]
    words = [w for w in parse(text) if a.t_from - 1e-3 <= w[0] < a.t_to]
    caps = []
    for c in chunk(words, a.max_words, a.max_chars):
        t0 = c[0][0] - a.t_from + a.at
        t1 = c[-1][1] - a.t_from + a.at
        txt = " ".join(x[2] for x in c).strip(".,")
        cap = {"text": txt, "t": round(t0, 2), "dur": round(max(0.25, t1 - t0 + 0.05), 2), "style": a.style}
        for x in c:
            key = re.sub(r"[^a-z']", "", x[2].lower())
            if key in emph:
                cap["color"] = emph[key]
        caps.append(cap)
    print(json.dumps(caps))


if __name__ == "__main__":
    main()
