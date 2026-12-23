
# Member 5 – Search and Filtering Developer

## Development Status

Implemented and tested.

The search and filtering API has been implemented using FastAPI and SQLAlchemy.

### Completed Functionalities

- Case-insensitive title search.
- Genre filtering.
- Release year filtering.
- OTT platform filtering.
- Combined multiple filters.
- SQLAlchemy query optimization using selectinload().
- API testing using cURL and Postman.
- Automated API route testing using pytest.

GitHub branch: `member-5-search-filtering`

## API Testing

The search and filtering API was tested successfully using cURL and Postman.

The following manual test cases were completed:

1. Case-insensitive title search.
2. Genre filtering.
3. Release-year filtering.
4. OTT platform filtering.
5. Combined title, genre, year, and platform filtering.
6. Search with no matching results.
7. Search without query parameters.
8. Invalid release-year input validation.

All valid requests returned HTTP 200 responses with expected results. Invalid year input returned HTTP 422 validation error.

## Automated Testing

Automated tests were created in:

`tests/test_search.py`

The following eight test cases were implemented:

1. Search by title.
2. Filter by genre.
3. Filter by release year.
4. Filter by OTT platform.
5. Combined filters.
6. Search with no matching results.
7. Search without filters.
8. Invalid year input.

The search route tests use pytest and monkeypatch to mock the search service.

### Complete Project Test Results

Command:

`python -m pytest -v`

Results:

- Genre API tests: 8 passed.
- Main API tests: 1 passed.
- Platform API tests: 8 passed.
- Search API tests: 8 passed.

**Total: 25 passed, 0 failed.**

## GitHub

Branch: `member-5-search-filtering`

All completed changes will be committed and pushed to the Member 5 branch.
