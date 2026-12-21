# Pack 27 quiz · Generators and caching

**After the Pack 27 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

### Q1. A fresh generator begins with value = yield 0. Why does sending 4 immediately fail, and how can the caller prepare it?

Answer and reason ______________________________________

### Q2. A subgenerator yields 2 and then returns 7. Its delegator assigns result = yield from child() and then yields result. What values does the caller see?

Answer and reason ______________________________________

### Q3. During active delegation, a caller throws ValueError. The child catches it and yields zero. What does the throw call return? What if neither generator handled it?

Answer and reason ______________________________________

### Q4. A started generator has a finally block. What should happen when it is closed while paused, and why should cleanup avoid yielding?

Answer and reason ______________________________________

### Q5. List the group keys for consecutive records E, E, W, E using groupby without sorting. Why could sorting be a mistake?

Answer and reason ______________________________________

### Q6. Why might a group iterator saved for later produce no rows after the outer groupby has advanced? Give a repair.

Answer and reason ______________________________________

### Q7. How does starmap call a two-argument function on a pair? What changes if one leading argument of a three-argument function was fixed using partial?

Answer and reason ______________________________________

### Q8. For the numbers 3, 1, 4 compare addition using accumulate without an initial value and reduce with initial value 0.

Answer and reason ______________________________________

### Q9. A two-entry LRU cache starts empty and receives X, Y, X, Z. Which entry leaves, and how many hits occurred?

Answer and reason ______________________________________

### Q10. A library branch keeps its ID when a new catalog revision changes its display label. Explain why a label cache keyed only by branch ID can be wrong and how to prevent it.

Answer and reason ______________________________________
