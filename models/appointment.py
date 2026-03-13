"""
Appointment model — appointment data is stored directly in MongoDB
as raw documents and queried via routes/appointments.py.

Schema (stored in 'appointments' collection):
{
    "_id":        ObjectId,
    "doctor_id":  str,      # Doctor._id
    "patient_id": str,      # User._id
    "date":       str,      # "YYYY-MM-DD"
    "time":       str,      # "HH:MM"
    "status":     str       # "booked" | "cancelled"
}

All CRUD operations are handled directly via pymongo in:
  - utils/scheduler.py  →  create_appointment, get_available_slots
  - routes/appointments.py  →  book, cancel, reschedule, list endpoints
"""
