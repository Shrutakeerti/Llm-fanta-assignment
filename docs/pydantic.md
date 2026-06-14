---

## docs/pydantic.md

````md
# Pydantic

Pydantic provides data validation using Python type annotations.

## BaseModel

The BaseModel class is used to define schemas.

```python
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
```
````
