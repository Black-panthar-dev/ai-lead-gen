# 🚀 AI Lead Generator

A full-stack application for scraping leads, generating personalized emails, and managing email campaigns using Python FastAPI backend and modern HTML/JavaScript frontend.

## Features

- **Lead Scraper** — Search and discover business leads with contact information
- **Email Generator** — Generate personalized emails for leads
- **Email Sender** — Send emails directly via SMTP (Gmail, custom servers)
- **Beautiful UI** — Responsive, modern interface with gradient design
- **API-First** — RESTful API with FastAPI and automatic documentation

## Tech Stack

- **Backend:** Python 3.9+, FastAPI, Uvicorn
- **Frontend:** HTML5, CSS3, JavaScript (Vanilla)
- **Email:** SMTP (Gmail compatible)
- **Web Scraping:** Beautiful Soup, Requests

## Project Structure

```
ai-lead-gen/
├── app.py                 # FastAPI application and routes
├── scraper.py            # Lead scraping module
├── email_generator.py    # Email generation logic
├── email_sender.py       # SMTP email sending
├── frontend.html         # Single-page application UI
├── requirements.txt      # Python dependencies
└── README.md            # This file
```

## Installation

### Prerequisites
- Python 3.9+
- pip or conda

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/ai-lead-gen.git
   cd ai-lead-gen
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure email (optional)**
   ```bash
   export SENDER_EMAIL="your-email@gmail.com"
   export SENDER_PASSWORD="your-app-password"
   export SMTP_SERVER="smtp.gmail.com"
   export SMTP_PORT="587"
   ```

## Running the Application

### Start the Backend Server

```bash
uvicorn app:app --reload --port 8001
```

The API will be available at `http://localhost:8001`

**API Documentation:** Open `http://localhost:8001/docs` in your browser for interactive API docs.

### Access the Frontend

Open `frontend.html` in your browser or serve it via a local server:

```bash
python -m http.server 8000
# Then visit http://localhost:8000/frontend.html
```

## API Endpoints

### GET `/`
Root endpoint - returns API status.

### GET `/leads?query={query}`
Search for leads matching the query.

**Response:**
```json
{
  "leads": [
    {
      "name": "Business 1",
      "email": "contact@business.com",
      "industry": "Technology",
      "website": "www.business.com"
    }
  ]
}
```

### POST `/generate-email`
Generate personalized email.

**Query Parameters:**
- `lead_name` (string): Name of the lead
- `business` (string): Business name

**Response:**
```json
{
  "email": {
    "subject": "Partnership Opportunity for Business Name",
    "body": "Email content..."
  }
}
```

### POST `/send-email`
Send email via SMTP.

**Query Parameters:**
- `recipient` (string): Email address
- `subject` (string): Email subject
- `body` (string): Email body

**Response:**
```json
{
  "status": {
    "status": "success",
    "message": "Email sent to recipient@example.com"
  }
}
```

### GET `/health`
Health check endpoint.

## Usage Guide

### 1. Search for Leads
- Go to the **Scraper** tab
- Enter a search query (e.g., "SaaS companies", "tech startups")
- Click "Search Leads"
- View discovered leads with contact information

### 2. Generate Email
- Go to the **Email Generator** tab
- Enter the lead's name
- Enter the business name
- Click "Generate Email"
- Review the personalized email content

### 3. Send Email
- Go to the **Email Sender** tab
- Enter recipient email
- Enter email subject
- Enter email body (or copy from generated email)
- Click "Send Email"
- Check the status message

## Configuration

### Email Credentials

Set environment variables to enable email sending:

```bash
export SENDER_EMAIL="your-email@gmail.com"
export SENDER_PASSWORD="your-app-password"  # Use Gmail app password
export SMTP_SERVER="smtp.gmail.com"
export SMTP_PORT="587"
```

**Note:** For Gmail, you need to [generate an app password](https://support.google.com/accounts/answer/185833) instead of using your regular password.

## Development

### Run with Hot Reload
```bash
uvicorn app:app --reload --port 8001
```

### Run Tests
```bash
# Add tests as needed
pytest
```

### Format Code
```bash
black .
```

## Dependencies

See `requirements.txt` for the complete list. Main packages:
- fastapi
- uvicorn
- requests
- beautifulsoup4
- python-multipart

## Future Enhancements

- [ ] Database integration (PostgreSQL/MongoDB)
- [ ] Advanced lead filtering
- [ ] Email templates
- [ ] Campaign scheduling
- [ ] Analytics dashboard
- [ ] User authentication
- [ ] Bulk operations
- [ ] API rate limiting

## Troubleshooting

### Port Already in Use
```bash
lsof -i :8001  # Find process using port 8001
kill -9 <PID>  # Kill the process
```

### Email Not Sending
- Verify SMTP credentials are set correctly
- Check that Gmail app password is used (not regular password)
- Ensure SMTP_PORT is 587 (not 25 or 465)

### CORS Issues
- Frontend and backend must be on different ports
- CORS is already enabled in app.py for all origins

## License

MIT License - Feel free to use this project for personal or commercial purposes.

## Contact & Support

For issues, questions, or suggestions, please open a GitHub issue or contact the maintainer.

---

**Happy lead generating! 🎯**
