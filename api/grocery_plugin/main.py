from typing import Union, Optional
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Item(BaseModel):
     name: str
     Price: float
     is_offer: Union[bool, None] = None
class Body(BaseModel):
     name: str
     age: int
     
@app.get("/item/{item_id}")
def read_item(item_id : int, q : Union[str, None] = None):
      return {"item,_id": item_id, "q" :q}
      
@app.put("/items/(item_id)")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}

@app.post('/make')
def myfunc(body: Body):
     return f' Hello {body.name} ! Your are {body.age} years old!'