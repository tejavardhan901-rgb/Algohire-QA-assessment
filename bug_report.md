# Bug Report: Invalid Booking Checkout Date Accepted

**Bug ID:** BUG-001  
**Title:** API accepts a booking where checkout date is earlier than check-in date.

**Module:** Booking API – Create Booking  
**Environment:** Restful Booker API  
**Endpoint:** `POST /booking`  
**Severity:** High  
**Priority:** High  

## Preconditions
The Restful Booker API is available.

## Steps to Reproduce
1. Open Postman.
2. Select the Create Booking request.
3. Set the request method to POST.
4. Enter the following request body:

```json
{
  "firstname": "Test",
  "lastname": "InvalidDate",
  "totalprice": 100,
  "depositpaid": true,
  "bookingdates": {
    "checkin": "2026-12-15",
    "checkout": "2026-12-10"
  },
  "additionalneeds": "Breakfast"
}
```

5. Send the request.

## Expected Result
The API should reject the request because the checkout date is earlier than the check-in date. It should return a suitable 4xx validation error.

## Actual Result
The API returned HTTP 200 OK and accepted the booking with invalid dates.

## Impact
Invalid booking date ranges can be stored in the system and may cause incorrect booking records and date-related processing issues.

## Evidence
- `evidence/api_invalid_checkout_date.png`

## Conclusion
The API should validate that the checkout date is later than or equal to the check-in date before creating a booking.



---

# Bug Report: Zero Total Price Accepted

**Bug ID:** BUG-002  
**Module:** Booking API – Create Booking  
**Endpoint:** `POST /booking`  
**Environment:** Restful Booker API  
**Severity:** Medium  
**Priority:** High  

## Steps to Reproduce
1. Open Postman.
2. Select Create Booking.
3. Set `totalprice` to `0`.
4. Keep the remaining booking details valid.
5. Send the request.

## Expected Result
The API should reject a booking with zero total price if the business rule requires a positive booking amount. A suitable validation error should be returned.

## Actual Result
The API returned HTTP 200 OK and accepted the booking with `totalprice: 0`.

## Impact
Zero-price bookings may result in incorrect booking and payment records.

## Evidence
- `evidence/api_zero_price_booking.png`

## Conclusion
The API should validate the booking price according to the application's business rules.