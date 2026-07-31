# AI Notes

## How AI was used
- I used AI assistance to scaffold the FastAPI project structure, define the API routes, and draft the initial test cases.
- The initial implementation was then reviewed and adjusted by me to fit the assignment requirements and ensure the endpoints behave predictably.

## What I validated and changed
- I verified that the API returns the expected JSON responses for add, list, filter, total, and delete operations.
- I adjusted the response model and error handling so invalid IDs and missing expenses return clear messages.
- I also ensured the tests cover the main success and failure cases rather than relying only on the AI-generated example.

## Suggestions I did not use
- I did not add a database layer because the assignment explicitly allows in-memory storage and it keeps the project simple and self-contained.
- I also did not implement the optional bonus features since the core requirements were the priority.
