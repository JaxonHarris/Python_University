# Workshop 1 · Who receives the operation?

After [Pack 16](../week_16/README.md) · Python 3.9+ · Four 20-minute blocks and one 30-minute challenge. Use a fresh scratch file per example. Each block allows five minutes to predict, five to run and ten to change and explain. On paper, draw an arrow from each expression to the method it invokes.

Meridian Library is moving from plain dictionaries to objects. Keep one question in view. When two objects could supply the same attribute, which one actually answers?

## A · Operations on a collection

A list subclass starts with iteration, indexing, slicing and list comparison. Override only operations whose meaning changes. Python normally looks up implicit special methods on the type. Writing a method with the same name into one instance is an unreliable way to change an operator.

```python
class Cart(list):
    def __init__(self, codes, capacity):
        super().__init__(codes)
        self.capacity = capacity

    def __str__(self):
        return f"{len(self)} of {self.capacity}"

    def __abs__(self):
        return abs(self.capacity - len(self))

    def __getitem__(self, index):
        value = super().__getitem__(index)
        if isinstance(index, slice):
            return Cart(value, self.capacity)
        return value

    def __getattr__(self, name):
        if name == "first" and self:
            return self[0]
        raise AttributeError(name)

cart = Cart(["A", "B"], 5)
print(cart, abs(cart), cart.first)
print(cart == Cart(["A", "B"], 7), type(cart[:1]).__name__)
cart.append("C")
print(cart[-1], cart)
```

Construction initializes the list before storing capacity. The distance to capacity is three even though the cart holds two items. The inherited `list.__eq__` compares contents and ignores capacity. The slice goes through our override and keeps the capacity. A missing attribute triggers `__getattr__` after ordinary lookup fails.

**Try it.** Add a method for `+` that combines two carts of equal capacity into a new cart. Return `NotImplemented` for unrelated types. Decide what should happen when capacities differ. Check that neither original changes. Explain why overriding append alone would leave other ways of growing a list.

## B · Factories and membership

An instance method receives the instance. A class method receives the class through which it was bound, even when inherited. A static method gets only the supplied arguments. A metaclass can customize membership checks through `__instancecheck__`.

```python
class CodeKind(type):
    def __instancecheck__(cls, value):
        return super().__instancecheck__(value) or cls.valid(value)

class Code(metaclass=CodeKind):
    created = 0

    def __init__(self, text):
        self.text = text

    @staticmethod
    def valid(text):
        return isinstance(text, str) and len(text) == 2

    @classmethod
    def parse(cls, text):
        if not cls.valid(text):
            raise ValueError("code")
        item = cls(text)
        cls.created += 1
        return item

    def show(self):
        return self.text.lower()

class Rare(Code):
    pass

item = Rare.parse("A2")
print(type(item).__name__, item.show(), Rare.created, Code.created)
print(isinstance("A2", Code), type("A2") is Code, Code.valid("A"))
```

Rare reads the inherited zero, then stores its own count. Passing a string to isinstance here can succeed without constructing a Code. That string still lacks show. Use explicit validation in ordinary applications where callers expect actual methods.

**Try it.** Create a Code first and then a new subclass. Predict the counter it initially reads. Give each subclass an explicit zero and compare. Explain why hard-coding Code in parse would break the factory.

## C · Three different uses of decorators

A function can transform a class. A class can construct a callable wrapper for a function. A factory can configure another wrapper. Identify when each line runs.

```python
from functools import update_wrapper, wraps

registered = []

def register(cls):
    registered.append(cls.__name__)
    return cls

@register
class Shelf:
    pass

class SmallShelf(Shelf):
    pass

class Count:
    def __init__(self, fn):
        update_wrapper(self, fn)
        self.fn = fn
        self.calls = 0

    def __call__(self, *args, **kwargs):
        self.calls += 1
        return self.fn(*args, **kwargs)

def prefix(mark):
    def decorate(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            return mark + fn(*args, **kwargs)
        return wrapper
    return decorate

@Count
@prefix("#")
def label(code):
    return code.upper()

print(registered, label.__name__, label.calls)
print(label(code="bay"), label.calls)
```

Only Shelf was explicitly decorated. Its transformation corresponds to `Shelf = register(Shelf)` after construction. The label binding corresponds to `Count(prefix("#")(label))` using the original function. Calls enter Count first. The wrapper keeps the original name with wraps and the callable object copies metadata with update_wrapper. This Count example wraps free functions. A replacement object used as a method would also need appropriate binding behavior.

**Try it.** Reverse the decorators and call the result twice. Compare `label.calls` with `label.__wrapped__.calls`. Why can a copied integer lag behind the live counter? Apply register explicitly to SmallShelf and record the new registry.

## D · Attribute precedence

A property suits one computed attribute. A reusable descriptor can apply one storage rule to several fields. Under ordinary instance lookup a readable data descriptor wins over the instance dictionary. Next comes an instance entry, then a non-data descriptor or ordinary class attribute. A descriptor defining assignment or deletion is a data descriptor. A descriptor with only a getter is non-data.

```python
class Count:
    def __set_name__(self, owner, name):
        self.slot = "_" + name

    def __get__(self, obj, owner=None):
        if obj is None:
            return self
        return getattr(obj, self.slot)

    def __set__(self, obj, value):
        if type(value) is not int or value < 0:
            raise ValueError("count")
        setattr(obj, self.slot, value)

    def __delete__(self, obj):
        delattr(obj, self.slot)

class Caption:
    def __get__(self, obj, owner=None):
        return self if obj is None else "standard"

class Bin:
    held = Count()
    free = Count()
    caption = Caption()

    @property
    def total(self):
        return self.held + self.free

a = Bin()
a.held, a.free = 2, 3
a.__dict__["held"] = 99
a.caption = "local"
print(Bin.held.slot, a.held, a.total, a.caption)
del a.held
print(hasattr(a, "held"), a.__dict__["held"])
```

Each field has a distinct descriptor instance. Python calls its naming hook during class creation. Values live in the bin under separate private names. The injected public entry loses to the data descriptor even after deletion removes its backing value. The caption assignment shadows the getter. A read-only property also has data descriptor precedence and raises AttributeError on ordinary assignment.

**Try it.** Add a second bin and verify independence. Try a negative count and a Boolean. Delete the local caption to expose the default. Predict what would go wrong if held and free shared one descriptor object storing just one slot name.

## Transfer · A crate of returns

Submit one scratch file and four short explanations to the instructor as S3-W1. No solution belongs in the shared deck.

1. Build Crate as a list subclass of item codes. Preserve ordinary indexing. Add a nonnegative integer limit using a reusable descriptor with class access and deletion. Reject invalid values including bool with ValueError. Missing storage must raise AttributeError.
2. Provide a static valid check for exactly two uppercase ASCII letters. A class method build validates all codes in a supplied list, rejects bad codes with ValueError and constructs the calling subclass. Direct construction may assume validated codes.
3. A read-only remaining property returns the limit minus the current length. Allow negative results. Use abs(crate) for the absolute distance to the limit. Add a non-data caption defaulting to "crate".
4. Write a class decorator that records only explicitly decorated classes in a list and returns each unchanged. Apply it to Crate alone. Apply a callable counting decorator outside a configurable prefix decorator to a free function that returns the remaining count as text. Preserve the name, keyword calls and results.
5. Show a subclass factory call, two independent limits, a rejected Boolean, shadow attempts on both fields, deletion, a negative remaining count and two decorated calls. Explain one operation dispatch, one binding choice, one precedence result and one decorator order.

**Rubric · 20 points.** Four each for collection operations, method binding, descriptor storage and precedence, decorator behavior, and tests with explanations. Revisit a weak block and repeat on a fresh collection under [course policy](../../POLICIES.md).

## Sources

Read the Python [data model](https://docs.python.org/3/reference/datamodel.html#special-method-names), [descriptor guide](https://docs.python.org/3/howto/descriptor.html#invocation-from-an-instance) and [wrapper utilities](https://docs.python.org/3/library/functools.html#functools.update_wrapper). References checked Dec 17, 2026.
