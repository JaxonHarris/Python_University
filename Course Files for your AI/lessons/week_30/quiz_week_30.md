# Pack 30 quiz · Gateways and tracing

**After the Pack 30 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

### Q1. Identify the arguments of a WSGI application and the type of each body chunk it yields.

Answer and reason ______________________________________

### Q2. A modern ASGI app receives scope, receive and send. What does each supply or do?

Answer and reason ______________________________________

### Q3. A caller receives a start event and a body event with more_body=True. Is this HTTP response complete? Explain.

Answer and reason ______________________________________

### Q4. A blocking database query runs directly inside an async endpoint. How could that affect a second request, and what design could help?

Answer and reason ______________________________________

### Q5. Why might thread-local storage confuse two concurrent async requests? Give a better option.

Answer and reason ______________________________________

### Q6. A middleware layer sets a ContextVar. Why should it keep the returned token and reset it in finally?

Answer and reason ______________________________________

### Q7. Distinguish a Pydantic request model from a dependency provider in a FastAPI handler.

Answer and reason ______________________________________

### Q8. Two spans share a trace ID. Which additional field would show that one is the direct child of the other?

Answer and reason ______________________________________

### Q9. One in ten traces is kept using a decision at the start. Must one in ten failures be retained? Explain a limitation.

Answer and reason ______________________________________

### Q10. Debug logging is disabled. Can computing a detailed argument for a debug call still consume time? Explain a mitigation.

Answer and reason ______________________________________
