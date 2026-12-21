# Pack 16 quiz · Building classes

Saturday Apr 10, 2027 after lab · 30 minutes, timed and closed-book. Work independently without notes, Python, internet or AI. Set a timer. Give a conclusion and a reason for each item, one point each. Submit all responses together as the Pack 16 quiz.

Use this setup for Q1–4. Reset it for each question.

```python
class Base:
    def __init__(self, code):
        self.code = code
def line(self):
    return self.prefix + self.code
attrs = {"prefix": "T", "read": line}
Tag = type("Tag", (Base,), attrs)
attrs["prefix"] = "X"
obj = Tag("8")
```

### Q1. What does obj.read() return? Account for the dictionary change.

Answer and reason ______________________________________

### Q2. Which initializer supplies code and why is it available?

Answer and reason ______________________________________

### Q3. What do type(obj) and type(Tag) return?

Answer and reason ______________________________________

### Q4. What happens if the bases argument is changed to (Base)?

Answer and reason ______________________________________

Use this setup for Q5–10. Each question starts fresh.

```python
class Meta(type):
    def __new__(mcls, name, bases, ns, *, level, **kw):
        print("start")
        ns["rank"] = level
        result = super().__new__(mcls, name, bases, ns, **kw)
        print("finish")
        return result
class Shelf:
    def __init_subclass__(cls, *, row, **kw):
        super().__init_subclass__(**kw)
        print(cls.rank, row)
class Map(Shelf, metaclass=Meta, level=4, row="K"):
    print("body")
```

### Q5. List the printed lines in order. Where does the hook run?

Answer and reason ______________________________________

### Q6. What additional output comes from calling Map() twice?

Answer and reason ______________________________________

### Q7. Which class does cls refer to in the hook? What is its metaclass?

Answer and reason ______________________________________

### Q8. Remove **kw only from the call to super().__new__. What fails?

Answer and reason ______________________________________

### Q9. Add colour="red" to the Map header. Which method rejects it and how?

Answer and reason ______________________________________

### Q10. Add rank = 9 inside the Map body. What will Map.rank be and why?

Answer and reason ______________________________________
