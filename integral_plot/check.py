#!/usr/bin/env python3
"""Self-check for the project "Integral Plot" (u04).

Run it in the project directory:

    python3 check.py

The script reads only the files your program produced. It never runs
your program, so generate the files first, then check them. Each
[fail] line names one requirement; fix it and run the script again.
"""
# Shared helpers for the project checkers.
#
# This file is not a checker on its own: `make.py` concatenates it with one
# module from `projects/` and writes a self-contained `check.py` for a student.
# Keep the helpers free of project knowledge; anything specific belongs in
# `projects/<name>.py`.

import csv
import os
import re
import sys


class Fail(Exception):
    pass


CHECKS = []
WARNINGS = []


def check(name):
    def register(function):
        CHECKS.append((name, function))
        return function
    return register


def warn(message):
    WARNINGS.append(message)


def read_text(path):
    if not os.path.exists(path):
        raise Fail("%s is missing" % path)
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def read_csv(path):
    if not os.path.exists(path):
        raise Fail("%s is missing" % path)
    with open(path, newline="", encoding="utf-8") as handle:
        rows = list(csv.reader(handle))
    if not rows:
        raise Fail("%s is empty" % path)
    return rows


def require_files(*names):
    missing = [name for name in names if not os.path.exists(name)]
    if missing:
        raise Fail("missing: %s" % ", ".join(missing))


def require_notes(*headings):
    text = read_text("notes.md")
    missing = [heading for heading in headings if heading not in text]
    if missing:
        raise Fail("notes.md has no section: %s" % " | ".join(missing))


def read_pnm(path):
    text = read_text(path)
    lines = [line.split("#")[0] for line in text.splitlines()]
    tokens = " ".join(lines).split()
    if not tokens:
        raise Fail("%s is empty" % path)
    magic = tokens[0]
    if magic not in ("P1", "P2", "P3"):
        raise Fail("%s starts with %r; use the text formats P1, P2 or P3" % (path, magic))
    try:
        width = int(tokens[1])
        height = int(tokens[2])
    except (IndexError, ValueError):
        raise Fail("%s: the width and the height are missing from the header" % path)
    index = 3
    maxval = 1
    if magic in ("P2", "P3"):
        try:
            maxval = int(tokens[3])
        except (IndexError, ValueError):
            raise Fail("%s: the maximum value is missing from the header" % path)
        index = 4
    channels = 3 if magic == "P3" else 1
    needed = width * height * channels
    values = tokens[index:]
    if len(values) != needed:
        raise Fail("%s: the header says %dx%d, which needs %d values, but the file has %d"
                   % (path, width, height, needed, len(values)))
    try:
        numbers = [int(value) for value in values]
    except ValueError:
        raise Fail("%s contains a value that is not an integer" % path)
    for number in numbers:
        if number < 0 or number > maxval:
            raise Fail("%s has the value %d, outside 0..%d" % (path, number, maxval))
    return {"magic": magic, "width": width, "height": height,
            "maxval": maxval, "values": numbers, "path": path}


def numbers_in(text):
    return [float(value) for value in re.findall(r"-?\d+(?:\.\d+)?", text)]


def functions_in(path, minimum=3):
    text = read_text(path)
    count = 0
    for line in text.splitlines():
        if re.match(r"^\s*def\s+\w+\s*\(", line):
            count += 1
    if count < minimum:
        raise Fail("%s defines %d functions; the brief asks for at least %d"
                   % (path, count, minimum))


def scan_sources(forbidden):
    for name in sorted(os.listdir(".")):
        if not name.endswith(".py") or name == "check.py":
            continue
        with open(name, encoding="utf-8") as handle:
            for number, line in enumerate(handle, start=1):
                code = line.split("#")[0]
                for token in forbidden:
                    if token in code:
                        warn("%s:%d uses %s; the brief asks for a different tool."
                             % (name, number, token))


def main():
    print("")
    print("Checking the project in %s" % os.getcwd())
    print("")
    passed = 0
    failed = 0
    for name, function in CHECKS:
        try:
            function()
        except Fail as error:
            failed += 1
            print("[fail] %s" % name)
            print("       %s" % error)
        except Exception as error:
            failed += 1
            print("[fail] %s" % name)
            print("       the check itself stopped: %s: %s" % (type(error).__name__, error))
        else:
            passed += 1
            print("[ok]   %s" % name)
    print("")
    for message in WARNINGS:
        print("[warn] %s" % message)
    if WARNINGS:
        print("")
    print("%d passed, %d failed" % (passed, failed))
    if failed:
        print("NOT READY YET - fix the [fail] lines above and run the script again.")
        return 1
    print("PROJECT READY - every automatic check passed. Show the program and notes.md.")
    return 0


# ------------------------------------------------------------- project
def values():
    table = read_csv("values.csv")
    header = [cell.strip().lower() for cell in table[0]]
    if header != ["x", "f"]:
        raise Fail("values.csv header is %s; expected x,f" % ",".join(header))
    data = []
    for number, row in enumerate(table[1:], start=2):
        if len(row) != 2:
            raise Fail("line %d of values.csv has %d cells, two expected"
                       % (number, len(row)))
        try:
            data.append((float(row[0]), float(row[1])))
        except ValueError:
            raise Fail("line %d of values.csv has a value that is not a number"
                       % number)
    return data


def errors():
    table = read_csv("errors.csv")
    header = [cell.strip().lower() for cell in table[0]]
    expected = ["method", "n", "approximation", "exact", "error"]
    if header != expected:
        raise Fail("errors.csv header is %s; expected %s"
                   % (",".join(header), ",".join(expected)))
    data = []
    for number, row in enumerate(table[1:], start=2):
        if len(row) != 5:
            raise Fail("line %d of errors.csv has %d cells, five expected"
                       % (number, len(row)))
        try:
            data.append({
                "line": number,
                "method": row[0].strip().lower(),
                "n": int(row[1]),
                "approximation": float(row[2]),
                "exact": float(row[3]),
                "error": float(row[4]),
            })
        except ValueError:
            raise Fail("line %d of errors.csv has a value that is not a number"
                       % number)
    return data


@check("the files named in the brief exist")
def files():
    require_files("math_lab.py", "integral.py", "values.csv", "rectangles.pgm",
                  "errors.csv", "report.txt", "notes.md")


@check("integral.py defines at least three functions")
def functions():
    functions_in("integral.py", 3)


@check("values.csv has at least one hundred increasing points")
def table():
    data = values()
    if len(data) < 100:
        raise Fail("values.csv has %d rows; one hundred points were asked for"
                   % len(data))
    for first, second in zip(data, data[1:]):
        if second[0] <= first[0]:
            raise Fail("x does not increase: %g followed by %g" % (first[0], second[0]))
    for x, f in data:
        if f < -0.05 or f > 1.05:
            raise Fail("the value f(%g) = %g is outside -0.05..1.05; the table is "
                       "for sin on 0..pi" % (x, f))


@check("errors.csv has three methods at three step counts")
def methods():
    data = errors()
    if len(data) < 9:
        raise Fail("errors.csv has %d rows; three methods at three step counts "
                   "give nine" % len(data))
    table = {}
    for record in data:
        table.setdefault(record["method"], set()).add(record["n"])
    if len(table) < 3:
        raise Fail("errors.csv has %d different methods; three were asked for"
                   % len(table))
    for method, counts in table.items():
        for n in (10, 100, 1000):
            if n not in counts:
                raise Fail("method %r has no row for n = %d" % (method, n))


@check("every error equals the difference between the approximation and the exact value")
def error_values():
    for record in errors():
        expected = abs(record["approximation"] - record["exact"])
        if abs(record["error"] - expected) > 0.0001:
            raise Fail("line %d: |%g - %g| is %g, not %g"
                       % (record["line"], record["approximation"], record["exact"],
                          expected, record["error"]))


@check("the error falls when the number of steps grows")
def convergence():
    table = {}
    for record in errors():
        table.setdefault(record["method"], {})[record["n"]] = record["error"]
    for method, values in table.items():
        if values.get(10, 0) <= values.get(100, 0):
            raise Fail("method %r: the error at n = 10 (%g) is not greater than at "
                       "n = 100 (%g)" % (method, values[10], values[100]))
        if values.get(100, 0) + 0.0000001 < values.get(1000, 0):
            raise Fail("method %r: the error at n = 100 (%g) is smaller than at "
                       "n = 1000 (%g)" % (method, values[100], values[1000]))


@check("rectangles.pgm is a 400 by 300 PGM picture")
def image():
    picture = read_pnm("rectangles.pgm")
    if picture["magic"] != "P2":
        raise Fail("rectangles.pgm is %s; the plot uses the PGM format P2"
                   % picture["magic"])
    if (picture["width"], picture["height"]) != (400, 300):
        raise Fail("the picture is %dx%d; the brief asks for 400x300"
                   % (picture["width"], picture["height"]))


@check("notes.md has both research notes")
def notes():
    require_notes("## The New Thing – a function from a module",
                  "## The New Thing – floating point numbers")


scan_sources(["dict("])


if __name__ == "__main__":
    sys.exit(main())
