# Flask Employee API

A simple REST API built with Flask, with a full Pytest test suite covering CRUD operations.

## Features
- Create, read, update, and delete employee records
- Built with Flask
- Tested with Pytest (6 test cases covering all endpoints)

## Tech Stack
- Python 3.14
- Flask
- Pytest

## Setup

1. Clone the repo
   \`\`\`bash
   git clone https://github.com/Keerthi030/flask-employee-api.git
   cd flask-employee-api
   \`\`\`

2. Create and activate a virtual environment
   \`\`\`bash
   python -m venv venv
   venv\Scripts\activate
   \`\`\`

3. Install dependencies
   \`\`\`bash
   pip install -r requirements.txt
   \`\`\`

4. Run the app
   \`\`\`bash
   python app.py
   \`\`\`

5. Run tests
   \`\`\`bash
   pytest
   \`\`\`

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /employees | Get all employees |
| POST | /employees | Add a new employee |
| GET | /employees/<id> | Get a single employee |
| PUT | /employees/<id> | Update an employee |
| DELETE | /employees/<id> | Delete an employee |