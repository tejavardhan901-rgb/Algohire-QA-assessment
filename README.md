# API tests

Run `python -m pytest api -v`.

The suite includes a dependent create/read/update/partial-update/delete flow and negative/authentication checks. It uses synthetic guest values and creates disposable bookings. The tests may need adjustment if the shared practice API changes or resets.

Important: the assessment also requires a Postman-compatible collection export, evidence for at least 3 documentation/behaviour differences, and a website-vs-API replay comparison. Pytest tests alone do not complete those written evidence requirements. Capture actual request/response evidence and never claim a documentation mismatch without comparing the live response to the published API docs.
