# Conference Room Booking App - Low Level Design (LLD)

## Classes and Responsibilities

### 1. Room
- Attributes: room_id, name, capacity, equipment, location
- Methods: matches_requirements(capacity, equipment)

### 2. User
- Attributes: user_id, name, email

### 3. Booking
- Attributes: booking_id, room_id, user_id, start, end, created_at, status
- Methods: overlaps(other_start, other_end)

### 4. BookingManager
- Attributes: rooms, users, bookings
- Methods: add_room, add_user, get_available_rooms, book_room, cancel_booking, list_bookings_for_user, list_bookings_for_room

## Relationships
- One Room → many Bookings
- One User → many Bookings

## Edge Cases
- No double booking for same room and slot
- Validate past time booking, invalid IDs, overlapping reservations
- Handle invalid cancellation gracefully
