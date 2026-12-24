# Member 5 – Search and Filtering Developer

## Development Status

**Implemented, tested, and integrated.**

The Search and Filtering API has been implemented using FastAPI, SQLAlchemy, and PostgreSQL.

### Completed Functionalities

- Case-insensitive partial title search.
- Genre filtering.
- Release-year filtering.
- OTT platform filtering.
- Combined multiple filters.
- SQLAlchemy query optimization using `selectinload()`.
- Dynamic query construction using SQLAlchemy `select()`.
- API testing using Swagger UI, cURL, and Postman.
- Automated API route testing using pytest.
- PostgreSQL integration verification.
- API router integration with the main application.

GitHub branch: `member-5-search-filtering`

## API Testing

The search and filtering API was tested successfully using PostgreSQL.

The following manual test cases were completed:

1. Case-insensitive title search.
2. Genre filtering.
3. Release-year filtering.
4. OTT platform filtering.
5. Combined title, genre, year, and platform filtering.
6. Search with no matching results.
7. Search without query parameters.
8. Invalid release-year input validation.
9. Valid but unmatched release year.

Results:

- Valid matching requests returned HTTP 200 with expected results.
- No matching records returned an empty JSON array (`[]`) with HTTP 200.
- Invalid year input returned HTTP 422 validation error.
- PostgreSQL connection was verified successfully.

## SQLAlchemy Query Optimization

The search service uses:

- SQLAlchemy `select()` for query construction.
- `selectinload()` for loading genre and platform relationships.
- Relationship `.any()` for genre and platform filtering.
- Conditional filters to support combined search criteria.
- `order_by(Title.name)` for alphabetical ordering.

These techniques help avoid unnecessary relationship-loading queries.

## PostgreSQL Index and Query Analysis

The following database tables and indexes were inspected:

- `titles`
- `genres`
- `platforms`
- `title_genres`
- `title_platforms`

The PostgreSQL execution plan for a partial title search was examined using `EXPLAIN ANALYZE`.

A sequential scan was observed for the current small dataset, which is reasonable at this scale.

Potential future improvements include pagination and PostgreSQL trigram indexes for large-scale partial text searches.

## Automated Testing

Automated tests are available in:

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

Two dependency deprecation warnings were reported. They did not affect test execution.

## API Integration

The following routers were verified in Swagger UI:

- Search and Filtering
- Movie and TV Show Management
- Platform Management
- Genre Management
- Movie–Genre Associations
- Movie–Platform Associations
- Authentication

## GitHub

Repository: https://github.com/Iniyavarshne22/OTT-Content-Aggregator-API

Branch: `member-5-search-filtering`

The completed Member 5 implementation and automated search tests have been pushed to the Member 5 branch. Any subsequent documentation updates will be committed and pushed to the same branch.