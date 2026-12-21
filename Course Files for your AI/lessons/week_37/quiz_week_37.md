# Pack 37 quiz · Idempotent commands

**After the Pack 37 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

### Q1. Two deliberate bookings have identical book and branch details. Should they share a key?

Answer and reason ______________________________________

### Q2. A response is lost. Which key belongs on the retry?

Answer and reason ______________________________________

### Q3. The supplied key exists for a different book. What should happen?

Answer and reason ______________________________________

### Q4. A stored refusal is replayed after restocking. Which outcome belongs to the old command?

Answer and reason ______________________________________

### Q5. Why group stock and receipt changes in one transaction?

Answer and reason ______________________________________

### Q6. The decrement occurred before BEGIN in the explicit transaction model. Can a later rollback undo it?

Answer and reason ______________________________________

### Q7. Does every integrity error mean a command was replayed?

Answer and reason ______________________________________

### Q8. A command commits before the response disappears. What should a healthy ledger contain?

Answer and reason ______________________________________

### Q9. Why check stock in addition to a repeated success reply?

Answer and reason ______________________________________

### Q10. Does closing the sole connection to a private SQLite database opened with `sqlite3.connect(":memory:")` preserve its receipts?

Answer and reason ______________________________________
