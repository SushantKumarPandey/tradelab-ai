from pydantic import BaseModel
from decimal import Decimal
class TradeIn(BaseModel): symbol:str; quantity:Decimal; price:Decimal
class TradeOut(BaseModel): id:int; symbol:str; side:str; quantity:Decimal; price:Decimal
