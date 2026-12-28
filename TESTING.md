
# OTT Content Aggregator API - Testing Documentation

## 1. Overview

This document describes the testing process for the OTT Content Aggregator API.

The project uses Pytest and FastAPI TestClient to verify API functionality, authentication, input validation, service logic, and API documentation.

## 2. Testing Tools

- Python
- Pytest
- FastAPI TestClient
- pytest-cov
- Monkeypatch for mocking
- Fake database sessions for service testing

## 3. Test Files

The following test files are available in the tests directory:

| Test File | Description |
|---|---|
| test_main.py | Home API and API documentation |
| test_auth.py | Registration, login, authentication and validation |
| test_genre.py | Genre API operations |
| test_platform.py | Platform API operations |
| test_title_genre.py | Title-Genre relationship APIs |
| test_title_platform.py | Title-Platform relationship APIs |
| test_genre_service.py | Genre service logic |
| test_platform_service.py | Platform service logic |
| test_title_genre_service.py | Title-Genre service logic |
| test_title_platform_service.py | Title-Platform service logic |

## 4. Test Coverage

The test suite covers:

- User registration and login
- Invalid authentication tokens
- Protected profile access
- Genre and platform CRUD operations
- Title-Genre associations
- Title-Platform associations
- Invalid request data
- Swagger and OpenAPI documentation
- Service-layer business logic

## 5. Running Tests

Install the required testing packages:

```bash
python -m pip install pytest pytest-cov httpx
```

Run all tests:

```bash
python -m pytest -v
```

Run tests with coverage:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

Generate an HTML coverage report:

```bash
python -m pytest --cov=app --cov-report=html
```

Open the generated report:

```bash
start htmlcov/index.html
```

## 6. Test Results

Latest recorded results:

- Total tests passed: 86
- Code coverage: 92%
- Test status: All tests passed

## 7. Mocking and Database Testing

API route tests use mocked service functions to verify request and response behaviour.

Service-layer tests use fake database sessions to test business logic without requiring a live PostgreSQL connection.

## 8. Conclusion

The testing suite verifies the major API endpoints, authentication workflows, input validation, relationships, and service-layer operations.

The recorded test coverage is 92%, with 86 passing tests.
