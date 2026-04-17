from typing import Dict

def generate_email(lead_name: str, business: str) -> Dict:
    """
    Generate personalized email content for a business lead
    Returns email subject and body
    """
    try:
        email_template = {
            "subject": f"Partnership Opportunity for {business}",
            "body": f"""
Dear {lead_name},

I hope this message finds you well. I came across {business} and was impressed by your work in the industry.

I believe there's a great opportunity for us to collaborate and create mutual value. I would love to discuss how we can work together.

Would you be available for a brief call this week?

Best regards,
Lead Generation Team
            """.strip()
        }
        return email_template
    except Exception as e:
        return {"error": str(e)}

def generate_personalized_email(lead_data: Dict) -> Dict:
    """
    Generate highly personalized email based on lead data
    lead_data should contain: name, company, industry, pain_point
    """
    try:
        subject = f"Tailored Solution for {lead_data.get('company', 'Your Business')}"
        body = f"""
Dear {lead_data.get('name', 'there')},

I noticed your company {lead_data.get('company', '')} operates in {lead_data.get('industry', '')}. 

I believe I can help with {lead_data.get('pain_point', 'your business challenges')}.

Let's connect for a quick conversation.

Best,
Team
        """.strip()
        
        return {"subject": subject, "body": body}
    except Exception as e:
        return {"error": str(e)}
