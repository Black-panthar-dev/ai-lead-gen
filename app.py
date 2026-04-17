from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict
from scraper import scrape_businesses
from email_generator import generate_email, generate_personalized_email
from email_sender import send_email, send_bulk_emails

app = FastAPI(title="AI Lead Generator")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "API working"}

@app.get("/leads")
def get_leads(query: str):
    leads = scrape_businesses(query)
    return {"leads": leads}

@app.post("/generate-email")
def generate_email_endpoint(lead_name: str, business: str):
    email = generate_email(lead_name, business)
    return {"email": email}

@app.post("/generate-personalized-email")
def generate_personalized_endpoint(lead_data: Dict = Body(...)):
    email = generate_personalized_email(lead_data)
    return {"email": email}

@app.post("/send-email")
def send_email_endpoint(recipient: str, subject: str, body: str):
    result = send_email(recipient, subject, body)
    return {"status": result}

@app.post("/send-bulk-emails")
def send_bulk_endpoint(recipients: List[str] = Body(...), subject: str = Body(...), body: str = Body(...)):
    result = send_bulk_emails(recipients, subject, body)
    return result

@app.get("/health")
def health_check():
    return {"status": "healthy"}