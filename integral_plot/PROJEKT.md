# Project – Integral Plot

**Individual Project Brief – Week 6 · u04**

Read the brief before our next meeting and bring your plan. We agree the deadline together.

## The Idea

You draw a curve, cover it with rectangles, and add up their areas. That is numerical integration, and it is the oldest useful thing a computer was asked to do. The program plots a function into a PGM picture, draws rectangles under it, computes the sum for ten, a hundred and a thousand rectangles, and compares every result with the exact value. The table of errors is the real result: it shows how fast the approximation improves, and that a better method buys you accuracy for free.

The same machinery answers a physics question: if you know the speed at every moment, the distance travelled is the area under the curve.

## What It Will Look Like

![A curve with rectangles under it](example.png)

*The picture below is one possible result: the curve with ten rectangles under it. The gaps and the overshoots you can see are the reason the sum is not exact.*

## Why This Project Is Yours

You wrote about mathematical analysis, integration and formal proofs, about space and time in theoretical physics, and about puzzles that have exactly one right answer. This project is the practical side of that: a definition turned into an algorithm, a proof replaced by a measured error, and a table that tells you whether the method is honest. Magic and Dungeons & Dragons also live here — dice are a distribution, and a distribution is an area.

## What You Already Have

- Lists, tuples, indexing and slices.
- `for` and `while`, conditions, comparison and logical operators.
- `%s`, `%d` and `%.6f` formatting, `len()`.
- Functions with parameters and `return`.
- Files inside `with`, the `csv` module, and PGM images.

## The New Thing

The `math` module and floating point. Find out how to:

1. Import a module and call a function from it; what `math.pi` gives you.
2. Which functions compute `sin`, `exp` and the square root, and what argument they expect.
3. Why `0.1 + 0.2` is not `0.3`, and what that means for comparing two sums.
4. How many digits after the decimal point your table needs to show that the error really falls.
5. What happens when you divide by a number that is almost zero.
6. Why the exact value of a definite integral can be written as a number, but the approximate one never is.

**Write it down:** Create `notes.md` with two sections: `## The New Thing – a function from a module` and `## The New Thing – floating point numbers`. In the first, explain in three sentences what `math.sin()` takes and returns and show one value you checked by hand. In the second, name the comparison between two floats that failed for you and why.

## The Plan

### Milestone 1 – A table of values

Create `math_lab.py`.

1. Print the values of `sin` for ten angles between `0` and `pi`, with three decimals.
2. Print the same table for `x` in one hundred steps, and count the rows.
3. Add a column with `x * x` and one with `exp(x) / 10`, so that three functions are visible side by side.
4. Check one value against a calculator and write it in `notes.md`.

At the end of this step you can produce a table of any function without a spreadsheet.

### Milestone 2 – Draw the curve

Create `integral.py`.

1. Build a grid of 400 by 300, background white.
2. Compute `y = sin(x)` for every column of the plot area and set the corresponding pixel dark, mapping the value `0..1` to the height of the picture.
3. Draw the two axes and the zero line.
4. Write `curve.pgm` with a `P2` header and open it.

At the end of this step the picture shows one clean hump between `0` and `pi`.

### Milestone 3 – Rectangles

1. For `n = 10`, draw `n` rectangles under the curve, each as wide as one step and as tall as the function at the left edge.
2. Compute the total area as the sum of heights times the step.
3. Draw a second picture with the rectangles filled in a light gray, so the gaps and the overshoots are visible.
4. Write `rectangles.pgm` and print the area with six decimals.

At the end of this step you can see why the sum is too small in one half and too large in the other.

### Milestone 4 – Three methods, three sizes

1. Write a function for the left sum, one for the right sum and one for the trapezoid rule.
2. Compute all three for `n = 10`, `100` and `1000`.
3. Compare each result with the exact value of the integral of `sin` from `0` to `pi`, which is `2`.
4. Write `errors.csv` with `method,n,approximation,exact,error`, formatted with `%.6f`.

At the end of this step the table has nine rows and three columns of errors.

### Milestone 5 – The error falls

1. For every method, check that the error for `n = 100` is smaller than for `n = 10`, and the one for `n = 1000` smaller still.
2. Write `report.txt` with the table in a readable form and one sentence per method about how fast its error falls.
3. Draw `errors.pgm`: three bars per `n`, one per method, scaled so that the largest error is the longest bar.
4. Say in `notes.md` which method you would trust with a hundred rectangles and why.

### Milestone 6 – The physics question

1. Take the speed `v(t) = 3 * t * t` on the interval from `0` to `2` seconds.
2. Compute the distance travelled as the area under that curve, with the trapezoid rule and one thousand steps.
3. Compare your result with the exact value `8` and print the error.
4. Add one paragraph to `report.txt` that says what the area means physically, and one sentence about the units.

## Example

```text
values.csv
x,f
0.000000,0.000000
0.031416,0.031411
0.062832,0.062791
...

errors.csv
method,n,approximation,exact,error
left,10,1.983524,2.000000,0.016476
left,100,1.999835,2.000000,0.000165
left,1000,1.999998,2.000000,0.000002
trapezoid,10,1.999984,2.000000,0.000016
trapezoid,100,2.000000,2.000000,0.000000
...

report.txt
sin on 0..pi, exact 2.000000
left: error falls about ten times when n grows ten times
trapezoid: error falls about a hundred times when n grows ten times
distance for v(t) = 3t^2 on 0..2: 8.000000
```

The numbers above come from an example run. Your step counts and your formatting decide yours.

## Requirements

- One program, `integral.py`, started from the terminal with `python3 integral.py`.
- Each method is a function that takes the bounds and the number of steps and returns the approximation.
- The function under the integral is also a function, so that the methods do not repeat the formula.
- `values.csv` has the header `x,f` and one hundred points between `0` and `pi`.
- `errors.csv` has the five columns from Milestone 4 and nine rows, and every `error` equals `abs(approximation - exact)` within `0.0001`.
- For every method the error for `10` is greater than for `100`, and for `100` greater than or equal to the one for `1000`.
- `rectangles.pgm` has a correct `P2` header and the rectangles are visible.

## Files

```text
integral_plot/
├── math_lab.py
├── integral.py
├── values.csv
├── curve.pgm
├── rectangles.pgm
├── errors.csv
├── errors.pgm
├── report.txt
└── notes.md
```

Commit the whole directory to your repository and push it.

Run `python3 check.py` in the project directory before you commit. It reads the files your program produced, not your code.

## How It Will Be Checked

- Every approximation is within `0.05` of the exact value for `n = 1000`.
- Each error equals the absolute difference between the approximation and the exact value.
- The errors fall when `n` grows, for all three methods.
- `errors.csv` has nine rows and the three method names from the brief.
- `values.csv` has one hundred rows with increasing `x` and values between `0` and `1`.
- The picture shows the curve and the rectangles, and the rectangle area agrees with the table.

**Hint:** Compute the step once as `(b - a) / n` and reuse it. If you recompute it inside the loop, the accumulated rounding error will be larger than the difference you are trying to show.

**Additional challenge:** Add Simpson's rule and compare it with the trapezoid on the same nine rows. Then integrate a function that is not smooth, for example a step, and explain in `report.txt` what happens to the order of convergence.

## Suggested Learning Resources

- [The `math` module – `sin`, `pi`, `exp`, `sqrt`](https://docs.python.org/3/library/math.html)
- [Floating point arithmetic – why `0.1 + 0.2` is not `0.3`](https://docs.python.org/3/tutorial/floatingpoint.html)
- [Defining functions – arguments and return values](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [The `csv` module – reading and writing tabular data](https://docs.python.org/3/library/csv.html)
- [Netpbm – description of the PGM format](https://netpbm.sourceforge.net/doc/pgm.html)

**Final goal:** By the end of this project, you should have a program that draws a function, covers it with rectangles, computes the area with three methods at three resolutions, writes the errors to a table, shows that the error falls with the number of steps, and answers one physics question with the same machinery — using functions, loops, arithmetic, files and images from the first weeks.
