# Stage 2 drills · Private feedback guide

Offer hints after a genuine attempt. For each exercise award one formative point for a correct result or workable repair and one for explaining the mechanism or giving the requested check. Accept equivalent valid solutions. Do not enter a practice percentage as a timed mock. For any weak skill, reteach the rule and use the second exercise on a later study day. Formal remediation requires a fresh equivalent retest under course policy.

## D2-01 · 1.1.1 · Import scope

**D2-01a** Move the import to module scope before the call. The helper's local binding cannot supply a module-level name.

**D2-01b** Use `import stock, sales` followed by `stock.total()` and `sales.total()`, assuming no arguments. Separate aliases also work.

## D2-02 · 1.1.2 · Search paths

**D2-02a** Use `import orchard` then `dir(orchard)`. A quoted name inspects a string, and dir may also include internal names.

**D2-02b** Inspect the source module's __file__ and the ordered entries in sys.path. Check which earlier directory supplied the file. Avoid publishing paths.

## D2-03 · 1.2.1 · Module startup

**D2-03a** Keep the function at module scope. Put the prompt in main and call main under `if __name__ == '__main__':`.

**D2-03b** Cached bytecode and live module state are separate. Assign `tally.total = 0` for a writable counter or call an explicit reset function.

## D2-04 · 1.2.2 · Package layout

**D2-04a** Define tally in farm/tools/counts.py. Add farm/__init__.py and farm/tools/__init__.py. Launch from the parent of farm.

**D2-04b** Use `from ..rules import clean` and run `python3 -m farm.tools.counts` from the directory containing farm.

## D2-05 · 1.3.1 · Dependencies

**D2-05a** A snapshot can capture unrelated dependencies. Document direct external dependencies and verify them in a clean environment before freezing a reproducible set.

**D2-05b** show requests metadata. install requests an exact release and may change the environment. Do not run either command for this fictional example.

## D2-06 · 2.1.1 · Exception details

**D2-06a** The tuple is empty. Index zero raises IndexError. Use `type(exc).__name__` to report the type without reading any argument.

**D2-06b** Use a try around the lookup and `except KeyError: return 'missing'`. A TypeError should propagate for separate diagnosis.

## D2-07 · 2.1.2 · Cleanup and success

**D2-07a** Convert inside try and handle ValueError. Append in else. Increment attempts in finally so both accepted and rejected rows are counted.

**D2-07b** Yes. The return expression holds a reference. Cleanup mutates that object before the caller receives it.

## D2-08 · 2.1.3 · Hierarchy

**D2-08a** The first handler already matches the subclass. Put the specific case first and handle only broader failures that can be recovered from.

**D2-08b** UnicodeDecodeError derives from UnicodeError and ValueError. PermissionError derives from OSError.

## D2-09 · 2.1.4 · Propagation

**D2-09a** A bare `raise` inside the active handler re-raises that exception. Returning a fallback would change the contract.

**D2-09b** Use `raise RuntimeError('missing column') from exc`. The new exception's __cause__ references the KeyError.

## D2-10 · 2.2.1 · Domain errors

**D2-10a** Use `class CapacityError(ValueError): pass` and raise it for 10. Inheritance lets a general value handler catch it.

**D2-10b** A conversion such as `int('bad')` raises a plain ValueError. Use `with self.assertRaises(CapacityError):` around a valid integer above capacity.

## D2-11 · 3.1.1 · Unicode units

**D2-11a** `'AB'` and `'é'` both occupy two UTF-8 bytes but have lengths two and one. No fixed divisor handles both.

**D2-11b** `ord('Ω')` is 937. ord accepts a single Unicode code point regardless of its encoded size. Empty or multi-code-point text fails.

## D2-12 · 3.2.1 · Immutable text

**D2-12a** String transformations return a result. Bind it with `tag = tag.strip().lower()`.

**D2-12b** False then True. Text compares the first different code point. Equal-width ASCII digit strings mirror numeric order.

## D2-13 · 3.2.2 · Predicates

**D2-13a** `'é7'` passes isalnum. Require `tag.isascii() and tag.isalnum()`. An empty string fails the second check.

**D2-13b** At least one cased character is required. Digits do not affect case. Require `s.isalpha() and s.isupper()` for alphabetic uppercase text.

## D2-14 · 3.2.3 · Search and order

**D2-14a** Use `if name.find('Pine') == -1:`. Pinehill gives 0 and Oak gives -1. A direct membership test is also valid.

**D2-14b** Use `sorted(labels, key=str.lower)`. The result is A, a, b, B. Equal lowercase keys retain input order.

## D2-15 · 4.1.1 · Design an interface

**D2-15a** A reserve method checks capacity and records a successful change once. A rejection leaves both fields unchanged and capacity never goes below zero.

**D2-15b** Use `for item in containers: item.water(2)`. Each receiver supplies a compatible method. This is polymorphism.

## D2-16 · 4.1.2 · Object relationships

**D2-16a** Shelf can contain a list of plant instances. A shelf cannot generally stand in for a plant. Use composition for this relationship.

**D2-16b** Both see the updated attribute. Create separate plant instances if each needs independent identity or store shelf-specific tags on the shelves.

## D2-17 · 4.2.1 · Shared and local state

**D2-17a** Initialize Tray.created on the class and increment `Tray.created` on construction. Set `self.seeds = 0` on each individual tray.

**D2-17b** Create a and b separately. Append only to a.labels. Require b.labels to remain empty and the lists to be distinct objects.

## D2-18 · 4.2.2 · Names and collisions

**D2-18a** The class bodies use _Rose__cost and _MiniRose__cost. A reader defined in Rose continues to read the base spelling.

**D2-18b** A single underscore signals convention. Double-leading names are rewritten to reduce collisions. Neither controls access. Keep all real secrets out of exercises.

## D2-19 · 4.3.1 · Method binding

**D2-19a** The bound method already supplies can, so the call gives one argument too many. Use `send(2)`.

**D2-19b** Inside refill call `self.add(1)` twice. A bare name searches local and enclosing or global scopes, not the instance's methods.

## D2-20 · 4.4.1 · Inspect attributes

**D2-20a** Check `hasattr(p, 'color')` before reading the value. If present, compare it with None. A None fallback alone would conflate the cases.

**D2-20b** Compare `vars(p)['zone']` and `vars(type(p))['zone']` when the immediate class defines the default. Ordinary attribute lookup shows only the winning value.

## D2-21 · 4.4.2 · Class metadata

**D2-21a** Use `[c.__name__ for c in D.__bases__]` and `[c.__name__ for c in D.__mro__]`. For this simple diamond they give B,C and D,B,C,A,object.

**D2-21b** Pair `type(t).__module__` with `type(t).__name__`. It identifies the defining module and class for these two examples.

## D2-22 · 4.5.1 · Single inheritance

**D2-22a** Use `return super().label() + ' shade'`. Calling self.label inside this override would recurse.

**D2-22b** Use `def __init__(self, name, price):` with `super().__init__(name)` before `self.price = price`. This restores the shared setup.

## D2-23 · 4.5.2 · Diamond lookup

**D2-23a** Forwarding after each transformation yields `'*A'` in the first order and `'* A'` in the second. The prefix shields a leading space.

**D2-23b** Direct invocation jumps past other classes in the resolution order. Forward with `super().prepare(text)`. Use input requiring both cleaning and a prefix and check the exact result.

## D2-24 · 4.5.3 · Identity and type

**D2-24a** For equal separate lists `a == b` is true and `a is b` is false. After `b = a` both are true.

**D2-24b** Use `isinstance(p, Plant)`. An unrelated Pot instance should be rejected. Exact type identity excludes subclasses.

## D2-25 · 4.6.1 · Initialization

**D2-25a** Assign `self.code = code` and `self.history = []` in __init__(self, code). The initializer must return None. Returning self raises TypeError.

**D2-25b** The dictionary is empty. The parameter was only assigned locally. Use `self.code = code`.

## D2-26 · 4.6.2 · Safe defaults

**D2-26a** Use labels=None and `self.labels = [] if labels is None else list(labels)`. This shallow copy isolates additions to the caller's list.

**D2-26b** Use `def __init__(self, capacity=8):` and `self.capacity = capacity`. Verify that Tray(0) stores 0 and Tray() stores 8. Avoid a truth-based fallback.

## D2-27 · 5.1.1 · Comprehensions

**D2-27a** `{n for n in nums if n > 10 and n % 2 == 0}` gives {12} for [10, 12, 12].

**D2-27b** [('A', 2), ('A', 5)] leaves A at 5 instead of 7. Accumulate with `totals[tag] = totals.get(tag, 0) + n` in a loop.

## D2-28 · 5.1.2 · Nested traversal

**D2-28a** `[n for row in rows for n in row]` yields [1, 2, 3]. A nested list result preserves row boundaries.

**D2-28b** `[[r[i] for r in rows] for i in range(2)]`. The missing second element raises IndexError. Check row lengths before transposing.

## D2-29 · 5.2.1 · Pattern guards

**D2-29a** Use `case ['buy', n] if n > 0:` with a body using n. The guard distinguishes zero from positive values.

**D2-29b** Use `case ['hold', tag] | ['save', tag]:`. Both alternatives bind tag for the common body. Different bound names are invalid.

## D2-30 · 5.2.2 · Loop completion

**D2-30a** Attach else to the for loop. Empty input reaches else, but a first-item hit breaks and bypasses it.

**D2-30b** Wrap both loops in a function. Return True at the first zero and return False after both loops. Breaking the inner loop alone leaves outer exhaustion possible.

## D2-31 · 5.3.1 · Lambda keys

**D2-31a** Use `sorted(rows, key=lambda pair: pair[0][-1])`. C1 and B1 remain tied in input order, then A3.

**D2-31b** `cost = lambda n, fee=4: n + fee`. cost(3, 0) is 3 whereas cost(3) is 7. Defaults apply when the argument is omitted.

## D2-32 · 5.3.2 · Iterators

**D2-32a** `list(map(lambda n: n*n, filter(lambda n: n > 0, values)))` gives [9]. Squaring first turns -2 into a positive 4.

**D2-32b** Materialize once as `data = list(it)` and use len(data) and data. Iterating the map to exhaustion consumes it.

## D2-33 · 5.3.3 · Enclosing state

**D2-33a** Use `def rate(k): return lambda n: n * k`. Store a = rate(2), b = rate(3). Calling a(4) and b(4) gives 8 and 12.

**D2-33b** Use `[lambda tag=tag: tag for tag in ['A','B']]`. Otherwise both read the final B through the same enclosing binding.

## D2-34 · 5.4.1 · Stream modes

**D2-34a** Use xb and a respectively. Reopening the existing binary target with xb raises FileExistsError. Append mode writes at the end.

**D2-34b** Keep CSV on standard output and progress on standard error, such as `print('ready', file=sys.stderr)` after importing sys. Status lines otherwise look like records.

## D2-35 · 5.4.2 · Text and bytes

**D2-35a** `copy = bytearray(raw)` followed by `copy[0] = ord('Z')`. Converting with bytes(copy) yields `b'ZB'`.

**D2-35b** Check `line == ''` before stripping. A blank line still contains a newline and must not conceal later records.

## D2-36 · 5.4.3 · Path objects

**D2-36a** `p = Path('reports') / 'day.txt'`. Inspect p.parent and p.name. Constructing the object creates nothing on disk.

**D2-36b** `sorted(child.name for child in p.iterdir() if child.is_dir())`. Filtering removes files and sorting makes order predictable.

## D2-37 · 6.1.1 · Test evidence

**D2-37a** A return of 7 passes the truth check. Use `self.assertEqual(parse('8'), 8)`.

**D2-37b** The call runs before the assertion receives its arguments. Use `self.assertRaises(ValueError, parse, '9')` or the context manager form.

## D2-38 · 6.1.2 · Debugging

**D2-38a** This is a logic error. A one-row input is skipped entirely. Use direct iteration or range(len(rows)) and retest empty and singleton inputs.

**D2-38b** Inspect the field's type on a synthetic row. Default CSV values are strings. Convert the numeric field and handle invalid conversion before adding.

## D2-39 · 6.2.1 · Team history

**D2-39a** For example, 'Accept zero delivery counts and test the boundary' and 'Clarify report heading'. Pair behavior with its test so a separate wording change can be reverted.

**D2-39b** Trim then reject an empty result. Test a whitespace-only tag and a padded valid tag. Resolve the shared lines with both authors and review the combined diff.

## D2-40 · 6.2.2 · Review and CI

**D2-40a** Example: 'With input 0 the parser rejects a valid count. The requirement accepts zero. Please test both 0 and -1 before changing the comparison.'

**D2-40b** A reused filename may retain a prior result. Give each test a fresh folder and cleanup. Run both orders then the full suite.

## D2-41 · 6.3.1 · AI instructions

**D2-41a** Example: 'Use only Python's standard library to parse nonnegative whole counts from synthetic text. Include a test showing that 0 succeeds and -1 fails.'

**D2-41b** A quoted field such as `"North, Bay",2` has one branch and one count. Request a CSV-aware parser and a test confirming exactly two fields.

## D2-42 · 6.3.2 · Independent review

**D2-42a** Check a valid header-only file and a missing file. The first should yield zero rows and the second should signal an unavailable input. A shared empty result hides the latter.

**D2-42b** Report counts by failure category. Pass a distinctive invented marker in a rejected row, then inspect both output streams for absence of the marker and presence of the count.
