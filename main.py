from fastapi import FastAPI, HTTPException, status

app= FastAPI()

item_list= [
  {"id":1, "name":'books', 'price': 50},
  {"id":2, "name":'groves', 'price': 50},
  {"id":3, "name":'tanks', 'price': 50},
  {"id":4, "name":'books', 'price': 60}
]

@app.get("/")
async def index():
  return {'Hello':'World'}

# Path Parameters
@app.get("/items/{item_id}")
async def get_by_id(item_id: int) -> dict:
  result= next((item for item in item_list if item['id']==item_id), None)
  if result is None:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"message":"Not found item!"})
  return HTTPException(status_code=status.HTTP_200_OK, detail=result)
@app.get("/items/name/{name}")
async def get_by_name(name: str):
  result= [item for item in item_list if item['name'].lower() == name.lower()]
  if len(result)==0:
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail={"message":"Not found item!"})
  return HTTPException(status_code=status.HTTP_200_OK, detail=list(result))

# Query Parameters
