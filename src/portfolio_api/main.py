from fastapi import FastAPI, HTTPException
from pydantic import BaseModel,Field

app = FastAPI(title="Portfolio API", description="API for managing portfolio data", version="1.0.0")

class HoldingIn(BaseModel):
    symbol: str = Field(min_length=1, max_length=10, description="The stock symbol of the holding")
    quantity:int=Field(gt=0, description="The quantity of the holding, must be greater than 0")
    price: float = Field(gt=0, description="The price of the holding, must be greater than 0")

class Holding(HoldingIn):
    id: int = Field(gt=0, description="The unique identifier of the holding, must be greater than 0")

holdings:list[Holding] = [
    Holding(id=1, symbol="AAPL", quantity=10, price=150.0),
    Holding(id=2, symbol="GOOGL", quantity=5, price=2500.0)
]

@app.get("/")
def read_root():
    return {"message": "Welcome to the Portfolio API!"}

@app.get("/holdings")
def list_holdings()->list[Holding]:
    return holdings

@app.get("/holdings/{holding_id}")
def get_holding(holding_id: int) -> Holding:
    for holding in holdings:
        if holding.id == holding_id:
            return holding
    raise HTTPException(status_code=404, detail="Holding not found")

@app.post("/holdings",status_code=201)
def create_holding(data:HoldingIn)->Holding:
    next_id = max((h.id for h in holdings), default=0) + 1
    new = Holding(id=next_id, **data.model_dump())
    holdings.append(new)
    return new

@app.put("/holdings/{holding_id}")
def update_holding(holding_id: int, data: HoldingIn) -> Holding:
    # check for the holding with the given id if exists then update it otherwise raise an exception
    for index, holding in enumerate(holdings):
        if holding.id == holding_id:
            updated_holding = Holding(id=holding_id, **data.model_dump())
            holdings[index] = updated_holding
            return updated_holding
    raise HTTPException(status_code=404, detail="Holding not found")

#delete a holding by id
@app.delete("/holdings/{holding_id}", status_code=204)
def delete_holding(holding_id: int):
    for index, holding in enumerate(holdings):
        if holding.id == holding_id:
            del holdings[index]
            return
    raise HTTPException(status_code=404, detail="Holding not found")