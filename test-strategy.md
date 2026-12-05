# Test strategy and improvements

## Test pyramid
- **Unit (largest share):** validate date/price calculations, input validation and business rules quickly in isolation.
- **API/service:** verify booking CRUD, authentication, validation, permissions and data consistency without browser overhead.
- **UI end-to-end (small stable smoke set):** cover the highest-value guest journey and key admin workflows.
- **Manual exploratory:** investigate usability, unusual state transitions, cross-browser behaviour and UI/API mismatches.

## Smoke suite
1. Public homepage loads.
2. Room information is visible.
3. A valid booking can be submitted.
4. Contact form accepts a valid message.
5. Admin can authenticate and view core booking/message screens (using authorised credentials).

## Regression suite
- Booking date boundaries, availability conflicts, required fields and total calculation.
- Guest/contact validation and error recovery.
- Admin room/booking/message state changes.
- API authentication, CRUD, negative cases and response schema.
- UI/API agreement for a booking created through the website.

## Release checklist
- Smoke tests pass in supported browsers.
- No open P0/P1 defects without explicit sign-off.
- API contract and authentication checks pass.
- Booking availability and date boundaries verified.
- Admin permissions checked.
- Accessibility and responsive spot checks complete.
- Test data cleaned/isolated; logs and evidence attached.
- Monitoring/error logs reviewed.

## Test data and flaky tests
Use unique synthetic guest data per run. Create dependent records inside the test and clean them up when safe. Never rely on shared environment state surviving between runs. Prefer API setup/teardown for test data where allowed. Use stable role/label/test-id locators; avoid fixed sleeps. Wait for observable state and capture diagnostics on failure. Mark environmental outages separately from product failures.

## First 3 quality measures
1. Escaped booking defects per release — indicates whether critical booking risks are missed.
2. Booking API/UI consistency rate — measures agreement between the three product layers.
3. Automated smoke pass rate and flaky rate — indicates release confidence and suite reliability.

## Five prioritised improvements
1. Enforce atomic availability checks to prevent overlapping bookings (high value; medium effort).
2. Add server-side validation and database constraints for dates, prices and references (high value; medium effort).
3. Make API error responses consistent and document actual validation/auth behaviour (high value; low/medium effort).
4. Add correlation IDs and structured logs for booking/contact failures (medium/high value; medium effort).
5. Add accessibility checks and responsive visual regression to CI (medium value; medium effort).

These are proposed improvements based on risk analysis, not claims that the live product has these defects.
