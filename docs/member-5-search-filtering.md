## Development Status

Implemented and tested.

The search and filtering API has been implemented using FastAPI and SQLAlchemy.

Completed functionalities:
- Case-insensitive title search.
- Genre filtering.
- Release year filtering.
- OTT platform filtering.
- Combined multiple filters.
- SQLAlchemy query optimization.
- API testing using cURL.

The API returned expected responses for successful searches, no-result searches, and invalid year input.

GitHub branch: member-5-search-filtering
## API Testing

The search and filtering API was tested successfully using both cURL and Postman.

The following test cases were completed:

1. Case-insensitive title search.
2. Genre filtering.
3. Release-year filtering.
4. OTT platform filtering.
5. Combined title, genre, year, and platform filtering.
6. Search with no matching results.
7. Search without query parameters.
8. Invalid release-year input validation.

All valid requests returned HTTP 200 responses with expected results. Invalid year input returned HTTP 422 validation error.

Postman was used to verify the search and filtering endpoints.