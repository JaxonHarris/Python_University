# Pack 26 quiz · Interfaces and factories

Saturday Jun 12, 2027 after the lab · 30 minutes, timed and closed-book. Start a timer. Work independently without notes, Python, internet or AI. Submit all ten answers together as the Pack 26 quiz. Each question earns one point for the conclusion and one for the reason.

### Q1. Two unrelated readers already implement the same method with the required signature. Which interface approach can describe both without changing their bases?

Answer and reason ______________________________________

### Q2. An ABC declares an abstract property and the child leaves it abstract. When would ordinary construction fail? Contrast a method overridden with the wrong signature.

Answer and reason ______________________________________

### Q3. A runtime-checkable protocol expects render(code). A class supplies render() with no code parameter. Why might an instance check succeed while a call fails?

Answer and reason ______________________________________

### Q4. Can a method accepting any object handle calls that promise only string inputs? Assume its return type and other parameters match. Explain the direction of substitution.

Answer and reason ______________________________________

### Q5. A inherits Root, B inherits Root and C inherits A then B. Write the ordinary MRO of C through object.

Answer and reason ______________________________________

### Q6. Inside A in the preceding example, which class is searched immediately after A when super is used on a C instance? Contrast an A instance.

Answer and reason ______________________________________

### Q7. Two metaclasses inherit directly from type and neither derives from the other. Can Python automatically combine their respective base classes without a compatible metaclass?

Answer and reason ______________________________________

### Q8. Which hook could supply a custom mapping before the class body executes? Why is a class decorator too late for that job?

Answer and reason ______________________________________

### Q9. A subclass header supplies key='desk'. Why should a registration hook consume key before delegating to the default object hook?

Answer and reason ______________________________________

### Q10. A registry returns one stored formatter object for every request. What problem can arise if it keeps a mutable history, and how would you test a repair?

Answer and reason ______________________________________
