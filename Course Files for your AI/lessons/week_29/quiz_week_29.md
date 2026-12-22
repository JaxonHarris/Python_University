# Pack 29 quiz · Concurrent work

**After the Pack 29 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

### Q1. Why might threads improve throughput for blocking reads without speeding up a pure Python arithmetic loop on ordinary CPython 3.12?

Answer and reason ______________________________________

### Q2. Two workers read the same old total before adding different deliveries. What can go wrong? Specify which steps must share one lock.

Answer and reason ______________________________________

### Q3. Why is checking Queue.empty() before a separate get unreliable with two consumers? Give a safe alternative for a prefilled queue.

Answer and reason ______________________________________

### Q4. How could acquiring two locks in opposite orders cause a deadlock? Propose a preventive rule.

Answer and reason ______________________________________

### Q5. A parent appends to a list after sending it over a local multiprocessing Pipe. Why might the worker see a different list?

Answer and reason ______________________________________

### Q6. Why should process startup be guarded by the main check when using spawn? Where should the target function be defined?

Answer and reason ______________________________________

### Q7. A timed join on a worker returns. What should you inspect before assuming the worker finished successfully?

Answer and reason ______________________________________

### Q8. Three tasks passed to gather complete in reverse order. How are their successful results arranged?

Answer and reason ______________________________________

### Q9. A semaphore admits two tasks simultaneously. Can the application still start 20 tasks in one second? Explain.

Answer and reason ______________________________________

### Q10. A caller times out waiting for a remote operation. Can it assume that the operation never happened? What should it check before retrying?

Answer and reason ______________________________________
