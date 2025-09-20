import pandas as pd
from datetime import datetime

CSV_FILE = "app/data/appointments.csv"

def load_appointments():
    return pd.read_csv(CSV_FILE)

def check_availability(doctor_name, date, start_time, duration_minutes=30):
    """
    Check if the requested slot is free.
    """
    df = load_appointments()
    requested_start = datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M")
    requested_end = requested_start + pd.Timedelta(minutes=duration_minutes)

    conflicts = []
    for _, row in df.iterrows():
        row_start = datetime.strptime(f"{row['date']} {row['start_time']}", "%Y-%m-%d %H:%M")
        row_end = datetime.strptime(f"{row['date']} {row['end_time']}", "%Y-%m-%d %H:%M")
        if row['doctor_name'] == doctor_name:
            if (requested_start < row_end) and (requested_end > row_start):
                conflicts.append(row)
    return conflicts

def save_appointment(patient_name, doctor_name, date, start_time, end_time, reason):
    df = load_appointments()
    new_id = df['appointment_id'].max() + 1
    new_row = {
        "appointment_id": new_id,
        "patient_name": patient_name,
        "doctor_name": doctor_name,
        "date": date,
        "start_time": start_time,
        "end_time": end_time,
        "reason": reason
    }
    df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
    df.to_csv(CSV_FILE, index=False)
    return new_row
