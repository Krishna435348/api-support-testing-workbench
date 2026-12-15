
# API Testing & Automation Workbench

A hands-on API testing project built with Python, Flask, Requests, and Pytest.

## Project Overview

This project demonstrates automated testing of REST API endpoints, including positive and negative test scenarios, response validation, and basic response-time checks.

## Technologies Used

- Python
- Flask
- Requests
- Pytest
- pytest-html

## API Endpoints Tested

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /posts/1 | Retrieve a post |
| GET | /posts/9999 | Validate missing post |
| POST | /posts | Create a post |
| PUT | /posts/1 | Update a post |
| DELETE | /posts/1 | Delete a post |
| GET | /health | Health check |

## Test Coverage

- Successful GET request
- GET request for a nonexistent resource
- Successful POST request
- POST request with missing title
- Successful PUT request
- PUT request for a nonexistent resource
- Successful DELETE request
- DELETE request for a nonexistent resource
- Response JSON structure and data types
- Basic response-time validation

## Test Results

10 automated tests passed successfully.

An HTML test report is generated using pytest-html.

## How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the API server

```bash
python app.py
```

### 3. Run automated tests

Open another terminal:

```bash
pytest -v
```

### 4. Generate HTML report

```bash
pytest -v --html=report.html --self-contained-html
```

## Project Structure

```text
api-support-testing-workbench/
├── app.py
├── test_api.py
├── requirements.txt
├── .gitignore
├── README.md
└── report.html
```

## Learning Outcomes

- REST API testing
- HTTP methods and status codes
- JSON response validation
- Positive and negative test cases
- Test isolation using Pytest fixtures
- Automated HTML test reporting

## Author

Built as a practical QA and API automation portfolio project.

## Test Evidence

### Pytest Results
![Pytest Results](screenshots/pytest-results.png)

### GitHub Actions CI
![GitHub Actions](screenshots/github-actions.png)
