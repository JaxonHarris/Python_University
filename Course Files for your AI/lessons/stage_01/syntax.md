# Workshop 1 · Read a garden program

[Garden desk workshops](garden.md) · Python 3.12 · 30 minutes

## 0–3 minutes · Recall

What does print display for a quoted number? What changes if you remove the quotes?

## 3–11 minutes · Read the rule

A language has three layers. Its **lexis** defines recognizable pieces, such as a name or quoted word. An unfinished quote prevents a complete string token. **Syntax** specifies how pieces fit. An if header needs a colon. Both kinds of mistake can surface as SyntaxError. **Semantics** concerns meaning. Adding sold pots to stock when you meant to subtract runs but gives the wrong count.

A compiler translates source into another representation. An interpreter carries out instructions. A native compiler can produce machine code ahead of time. CPython normally tokenizes and parses a module, compiles it to bytecode and interprets that bytecode. A malformed final line can prevent even the first line of that module from running.

An expression like `2 + 3` produces a value. An assignment statement like `pots = 5` binds a name to an object. Reserved keywords like `if` have grammar jobs and cannot name variables. Start ordinary names with a letter or underscore, then use letters, digits or underscores. Prefer descriptive lowercase names with underscores and spaces around assignment. Names are case sensitive.

Use four spaces per block level. Missing indentation or inconsistent dedents can prevent parsing. A misplaced but valid indent may change behavior. A hash outside a string starts a comment. Use comments to explain a choice or temporarily disable a line while leaving a valid block.

## 11–18 minutes · Predict, check and change

Trace this example on paper, then click **Try this code** to run it.

```python
pot_count = 0b101  # five pots
opening = pot_count
pot_count = 0xA
label = "Mira's bed"
active = True
if active:
    print(label, opening, pot_count)
    # print("staff copy")
print(0.1 + 0.2 == 0.3)
```

Compare your trace with this output.

```text
Mira's bed 5 10
False
```

The integer literals use binary and hexadecimal. Rebinding pot_count leaves opening pointing at five. The label is a str and the flag a bool. Decimal fractions such as 0.1 often have only approximate binary float representations. Tiny differences can defeat exact equality. For whole cents, use integers. Change the flag to False and mark which line still runs.

## 18–28 minutes · Independent checks

**G1.1.1** Classify an unclosed string, an if header missing its colon and a total that subtracts a delivery. Which could run? Describe CPython’s two execution roles.

**G1.2.1** Write a two-line block using if and a print call. Add a second print, temporarily disable it and identify a keyword, expression and statement. What if the first print loses its indent?

**G1.3.1** Represent the text Sam’s plot, a closed flag, seven pots and half a liter as four literals. Explain one risk of accumulating decimal fractions.

**G1.3.2** Review `2beds`, `class` and `BedCount`. Write a conventional assignment for six beds, bind a second name to it and change the first to nine. Trace both.

## 28–30 minutes · Teach back

Explain why a program can run and still give a wrong answer. Record one change you tested and its effect. [Return to the workshop map](garden.md).
