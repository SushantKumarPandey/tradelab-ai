from pydantic import BaseModel
class WatchlistIn(BaseModel): symbol:str
class WatchlistOut(BaseModel): id:int; symbol:str
