from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2
current_step = 0

claim_data = {}
app = FastAPI()
conn = psycopg2.connect(
    host="localhost",
    database="insurance_db",
    user="postgres",
    password="cfg1234"
)

cursor = conn.cursor()

print("✅ PostgreSQL Connected Successfully")

class ChatRequest(BaseModel):
    message: str
    email: str


@app.get("/")
def home():
    return {
        "message": "Insurance Claim Assistant API Running"
    }
current_step = 0
@app.post("/chat")
def chat(request: ChatRequest):
    print("MESSAGE RECEIVED:", request.message)
    global current_step, claim_data

    user_message = request.message
    claim_data["email"] = request.email

    if current_step == 0:
        claim_data["incident"] = user_message
        current_step += 1
        reply = """
I'm sorry to hear about the accident.

First of all, is everyone safe and are there any injuries?

"""

    elif current_step == 1:
        claim_data["safety_status"] = user_message
        current_step += 1
        reply = """
I'm glad to hear that.

To begin the claim process, could you please provide your Policy Number?
"""

    elif current_step == 2:
        claim_data["policy_number"] = user_message
        current_step += 1
        reply = "Thank you. May I have your Full Name?"

    elif current_step == 3:
        claim_data["customer_name"] = user_message
        current_step += 1
        reply = "Thank you. What type of claim would you like to file? (Motor / Health / Travel)"

    elif current_step == 4:
        claim_data["claim_type"] = user_message
        current_step += 1
        reply = "Could you please provide the Date of Incident?"

    elif current_step == 5:
        claim_data["incident_date"] = user_message
        current_step += 1
        reply = "Where did the incident occur?"

    elif current_step == 6:
        claim_data["location"] = user_message
        cursor.execute(
            """
            INSERT INTO claims (
              customer_name,
              email,
              policy_number,
              claim_type,
              incident_date,
              location
            )
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (
               claim_data["customer_name"],
               claim_data.get("email", ""),
               claim_data["policy_number"],
               claim_data["claim_type"],
               claim_data["incident_date"],
               claim_data["location"]
            )
        )

        conn.commit()
        reply = f"""
✅ Claim Summary

Policy Number: {claim_data['policy_number']}

Customer Name: {claim_data['customer_name']}

Claim Type: {claim_data['claim_type']}

Incident Date: {claim_data['incident_date']}

Incident Location: {claim_data['location']}

✅ Claim submitted successfully.
"""

        current_step = 0
        claim_data = {}
    
    return {
        "response": reply
    }

    

