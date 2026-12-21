# Pack 20 quiz · Services and logging

**After the Pack 20 lab · 10 questions · Timed · Closed-book**

This is the paper copy, to read or print once you have taken the quiz. Take the quiz
itself in the dashboard: it runs the timer, checks your answers and records your score.
You get one try. Use no notes, lessons, Python, internet or AI. Each question earns one
point for the answer and one for the reason.

### Q1. A client knows the path and wants to replace the complete resource state. Which method fits, and what does repeating the same request mean for the intended state?

Answer and reason ______________________________________

### Q2. An API has created a book in response to POST. Which success status and header can direct the client to the new book?

Answer and reason ______________________________________

### Q3. A known book supports GET only. How should a disallowed PUT response differ from a request for a missing book? Include the required header.

Answer and reason ______________________________________

### Q4. Why should a client skip JSON decoding after receiving 204?

Answer and reason ______________________________________

For Q5–7 the service accepts only an object containing a single integer field named copies in the range 0–9. Malformed JSON gives 400, contract failures give 422 and success gives 204. Each request starts with 6 copies. Failed requests leave the old state intact.

### Q5. Compare the status and final count for an incomplete opening brace and a valid empty list.

Answer and reason ______________________________________

### Q6. What happens with `{"copies":true}`? Why would an isinstance check against int alone be inadequate?

Answer and reason ______________________________________

### Q7. What happens with `{"copies":0}`? Explain a pitfall of testing truthiness.

Answer and reason ______________________________________

### Q8. A logger set to INFO has a single handler set to WARNING and propagation disabled. Which of DEBUG, INFO and ERROR reach the destination, assuming no filters?

Answer and reason ______________________________________

### Q9. A child and its parent each have a handler writing to the same destination. Both accept a warning. Why might one call produce two lines and how could you avoid that?

Answer and reason ______________________________________

### Q10. Why can a successful assertLogs check still miss a mistake in the normal stream formatter? Name a separate check.

Answer and reason ______________________________________
