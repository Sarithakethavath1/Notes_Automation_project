# Notes Automation Framework

## Project Overview

This project is an Enterprise-Level End-to-End Hybrid Automation Framework developed using:

- Selenium WebDriver
- Python
- Pytest
- Requests Library
- Selenium Grid
- Docker
- Jenkins CI/CD
- MCP Utilities
- Parallel Execution
- Allure Reporting
- HTML Reporting

The framework automates:

- UI Testing
- API Testing
- Hybrid UI + API Validation
- Parallel Execution
- Distributed Execution
- Performance Testing


# Application Under Test

## UI

https://practice.expandtesting.com/notes/app

## API

https://practice.expandtesting.com/notes/api/api-docs/


# Technologies Used

- Python
- Selenium
- Pytest
- Requests
- Selenium Grid
- Docker
- Jenkins
- Allure Reports
- Pytest HTML Reports
- WebDriver Manager
- pytest-xdist
- pytest-rerunfailures


# Framework Features

## UI Automation

- Login Validation
- Invalid Login Validation
- Create Note
- View Notes
- Delete Note
- Refresh Validation
- UI Validations

## API Automation

- API Login
- GET Notes API
- DELETE Notes API
- API Response Validation

## Hybrid Testing

- Create Note in UI → Validate in API
- Delete Note in API → Validate in UI

## Advanced Features

- Selenium Grid Integration
- Docker Execution
- Parallel Execution
- Jenkins CI/CD
- MCP Utilities
- Retry Mechanism
- Performance Testing
- Logging
- Screenshot Capture
- Allure Reporting
- HTML Reporting
- VNC Live Browser Monitoring


# Project Structure


Notes_Automation_project
│
├── tests
├── logs
├── screenshots
├── reports
├── allure-results
├── utils
│   ├── logger.py
│   ├── mcp_utils.py
│   └── self_healing.py
├── grid
├── ci_cd
├── conftest.py
├── requirements.txt
├── pytest.ini
├── Dockerfile
├── docker-compose.yml
└── README.md