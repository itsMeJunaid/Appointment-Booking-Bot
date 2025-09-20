from fastapi import FastAPI
from pydantic import BaseModel
from app.agent import handle_appointment_request

app = FastAPI(title="Appointment Booking Bot")

class AppointmentRequest(BaseModel):
    patient_name: str
    doctor_name: str
    date: str       # Format: YYYY-MM-DD
    start_time: str # Format: HH:MM
    reason: str = "General"

@app.post("/book")
def book_appointment(request: AppointmentRequest):
    result = handle_appointment_request(
        patient_name=request.patient_name,
        doctor_name=request.doctor_name,
        date=request.date,
        start_time=request.start_time,
        reason=request.reason
    )
    return result

@app.get("/")
def read_root():
    return {"message": "Welcome to the Appointment Booking AI Bot!"}
