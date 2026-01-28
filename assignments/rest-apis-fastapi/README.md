# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn to build modern, production-ready REST APIs using the FastAPI framework. You'll practice designing API endpoints, handling HTTP requests and responses, and implementing data validation to create a fully functional web service.

## 📝 Tasks

### 🛠️ Create a Basic API with FastAPI

#### Description
Build a simple REST API using FastAPI that serves data about a collection of items (books, movies, products, etc. of your choice).

#### Requirements
Completed program should:

- Set up a FastAPI application with proper imports and initialization
- Create at least 3 API endpoints (GET, POST, and DELETE operations)
- Define data models using Pydantic for request/response validation
- Return proper HTTP status codes for different scenarios
- Include basic error handling for invalid requests
- Example endpoints:
  ```python
  GET /items - retrieve all items
  POST /items - create a new item
  GET /items/{item_id} - retrieve a specific item
  DELETE /items/{item_id} - delete an item
  ```

### 🛠️ Add Data Persistence and Advanced Features

#### Description
Enhance your API with data storage and additional features for a more realistic application.

#### Requirements
Completed program should include:

- Store API data in a JSON file or simple database (SQLite)
- Implement data persistence (save and load operations)
- Add query parameters for filtering or pagination
- Include request validation with appropriate error messages
- Document your API with docstrings for each endpoint
- Test your API using FastAPI's automatic Swagger UI documentation (accessible at `/docs`)
