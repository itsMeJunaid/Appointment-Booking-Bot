from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
from app.utils import check_availability, save_appointment

load_dotenv()

llm = ChatOpenAI(
    model="deepseek/deepseek-r1:free",
    openai_api_base="https://openrouter.ai/api/v1",
    openai_api_key=os.getenv("OPENROUTER_API_KEY")
)

def handle_appointment_request(patient_name, doctor_name, date, start_time, reason="General"):
    conflicts = check_availability(doctor_name, date, start_time)
    
    if conflicts:
        # If conflict, generate LLM message suggesting alternatives
        conflict_times = ", ".join([f"{row['start_time']}-{row['end_time']}" for row in conflicts])
        prompt = f"The slot {start_time} on {date} for {doctor_name} is taken. Conflicting times: {conflict_times}. Suggest alternative nearby times."
        response = llm.invoke(prompt)
        return {"status": "conflict", "message": response.content, "conflicts": conflict_times}
    
    # Otherwise, save appointment
    end_time = (pd.to_datetime(start_time, format="%H:%M") + pd.Timedelta(minutes=30)).strftime("%H:%M")
    appointment = save_appointment(patient_name, doctor_name, date, start_time, end_time, reason)
    prompt = f"Appointment confirmed for {patient_name} with {doctor_name} on {date} at {start_time}-{end_time}."
    response = llm.invoke(prompt)
    return {"status": "confirmed", "message": response.content, "appointment": appointment}
