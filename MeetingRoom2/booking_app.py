# booking_app.py

import uuid
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from typing import List, Dict, Optional, Set

def gen_id(prefix: str = "") -> str:
    return prefix + str(uuid.uuid4())[:8]

@dataclass
class Room:
    room_id: str
    name: str
    capacity: int
    equipment: Set[str] = field(default_factory=set)
    location: Optional[str] = None

    def matches_requirements(self, capacity: Optional[int] = None, equipment: Optional[Set[str]] = None) -> bool:
        if capacity is not None and self.capacity < capacity:
            return False
        if equipment and not equipment.issubset(self.equipment):
            return False
        return True

@dataclass
class User:
    user_id: str
    name: str
    email: Optional[str] = None

@dataclass
class Booking:
    booking_id: str
    room_id: str
    user_id: str
    start: datetime
    end: datetime
    created_at: datetime = field(default_factory=datetime.utcnow)
    status: str = "ACTIVE"

    def overlaps(self, other_start: datetime, other_end: datetime) -> bool:
        return self.status == "ACTIVE" and (self.start < other_end and other_start < self.end)

class BookingManager:
    def __init__(self):
        self.rooms: Dict[str, Room] = {}
        self.users: Dict[str, User] = {}
        self.bookings: Dict[str, Booking] = {}

    def add_room(self, name: str, capacity: int, equipment: Optional[List[str]] = None, location: Optional[str] = None) -> Room:
        rid = gen_id("R-")
        room = Room(room_id=rid, name=name, capacity=capacity, equipment=set(equipment or []), location=location)
        self.rooms[rid] = room
        return room

    def add_user(self, name: str, email: Optional[str] = None) -> User:
        uid = gen_id("U-")
        user = User(user_id=uid, name=name, email=email)
        self.users[uid] = user
        return user

    def is_room_available(self, room_id: str, start: datetime, end: datetime) -> bool:
        for b in self.bookings.values():
            if b.room_id == room_id and b.overlaps(start, end):
                return False
        return True

    def get_available_rooms(self, start: datetime, end: datetime, capacity: Optional[int] = None, equipment: Optional[Set[str]] = None) -> List[Room]:
        result = []
        for room in self.rooms.values():
            if not room.matches_requirements(capacity, equipment):
                continue
            if self.is_room_available(room.room_id, start, end):
                result.append(room)
        return result

    def book_room(self, user_id: str, room_id: str, start: datetime, end: datetime):
        if start >= end:
            raise ValueError("Start must be before end")
        if not self.is_room_available(room_id, start, end):
            raise ValueError("Room already booked for this slot")
        bid = gen_id("B-")
        booking = Booking(booking_id=bid, room_id=room_id, user_id=user_id, start=start, end=end)
        self.bookings[bid] = booking
        return booking

    def cancel_booking(self, booking_id: str, user_id: Optional[str] = None, force: bool = False):
        if booking_id not in self.bookings:
            raise ValueError("Booking not found")
        b = self.bookings[booking_id]
        if b.status == "CANCELLED":
            raise ValueError("Already cancelled")
        if user_id and b.user_id != user_id and not force:
            raise ValueError("Unauthorized cancellation")
        b.status = "CANCELLED"
        return b

    def list_bookings_for_user(self, user_id: str):
        return [b for b in self.bookings.values() if b.user_id == user_id]

def demo():
    bm = BookingManager()
    r1 = bm.add_room("Emerald", 6, ["projector", "whiteboard"], "1st Floor")
    u1 = bm.add_user("Alice")
    start = datetime.utcnow() + timedelta(hours=1)
    end = start + timedelta(hours=2)
    b = bm.book_room(u1.user_id, r1.room_id, start, end)
    print(f"Booked: {b.booking_id} for {r1.name}")
    bm.cancel_booking(b.booking_id, u1.user_id)
    print(f"Cancelled: {b.booking_id}")

if __name__ == "__main__":
    demo()
