# FastAPI

FastAPI is a modern, high-performance web framework for building APIs with Python.

## Features

- Fast development
- Automatic API documentation
- Data validation using Pydantic
- Based on Python type hints

## Example

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}
```
