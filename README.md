# Mini Resume Collector API

A simple FastAPI-based backend application that collects candidate resume details and stores them in memory.

---

## Python Version Used
Python 3.13

---

## Installation Steps

1. Clone the repository:
   git clone https://github.com/your-username/miniresume-alphia-jose.git

2. Navigate into the project folder:
   cd miniresume-alphia-jose

3. Create a virtual environment:
   python -m venv venv

4. Activate the virtual environment (Windows):
   venv\Scripts\activate

5. Install dependencies:
   pip install -r requirements.txt

---

## Steps to Run the Application

Run the following command:

uvicorn main:app --reload

Then open your browser and visit:
http://127.0.0.1:8000/docs

---

## Example API Request

POST /resumes

Request Body:
{
  "name": "Alphia Jose",
  "email": "alphia@example.com",
  "phone": "9876543210",
  "skills": ["Python", "FastAPI", "Git"]
}

Response:
{
  "message": "Resume added successfully",
  "data": {
    "name": "Alphia Jose",
    "email": "alphia@example.co
