# FastAPI Basics

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class House(BaseModel):
    sqft: int
    bedrooms: int

@app.post("/predict")
def predict(house: House):
    return {"sqft": house.sqft}
```

Type hints drive validation and the automatic `/docs` page. Invalid input returns 422 with field-level detail.
