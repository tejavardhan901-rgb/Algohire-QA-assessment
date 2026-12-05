# Product brief — hotel / bed-and-breakfast booking platform

## Product purpose
The assessment describes a practice bed-and-breakfast product with a public booking website and an admin area. Guests can browse rooms, make bookings and contact the owner. The owner uses the admin area to manage rooms, bookings and messages.

## User groups and goals
1. **Prospective guest** — view room information, facilities and availability; decide whether to book.
2. **Guest making/managing an enquiry or booking** — submit accurate contact and booking details and receive clear confirmation or feedback.
3. **Property owner / administrator** — manage rooms, bookings and guest messages accurately and securely.

## Core flows to validate
- Browse rooms: open public site → inspect room details → understand price/availability.
- Booking: choose dates/room → enter guest details → submit → receive confirmation; verify the booking is reflected in admin/API where applicable.
- Contact: enter contact details/message → submit → receive success or validation feedback → verify message appears to the owner.
- Admin: authenticate → view/manage rooms, bookings and messages → confirm public-facing state reflects permitted changes.

## Ranked business risks (initial hypotheses, not observed defects)
1. A booking is accepted for unavailable dates, causing double booking.
2. A valid booking is lost or saved with incorrect guest/date/price details.
3. Admin changes do not appear on the public site or vice versa.
4. Guest contact messages are lost or exposed to an unauthorised user.
5. Invalid dates or malformed input are accepted and corrupt booking data.

## Assumptions and product-owner questions
- What are the exact rules for same-day check-in/check-out and date boundaries?
- Is room availability checked atomically when two guests book concurrently?
- What confirmation should a guest receive and through which channel?
- Which admin roles and permissions exist?
- Can a guest amend or cancel a booking, and under what policy?
- Are prices inclusive of taxes/fees and how are totals calculated?
- What are the supported browsers, mobile breakpoints and accessibility target?

Validate these hypotheses against the running product. Do not report them as bugs without evidence.
