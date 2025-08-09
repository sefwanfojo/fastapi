from fastapi import FastAPI
app=FastAPI()
from enum import Enum

class AvailableCuisines(str, Enum):
    indian = "indian"
    italian = "italian"
    chinese = "chinese"
    mexican = "mexican"
    japanese = "japanese"
    
food_items = {
    "indian": ["biryani", "paneer", "dal", "roti"],
    "italian": ["pizza", "pasta", "lasagna"],
    "chinese": ["noodles", "fried rice", "spring rolls"],
    "mexican": ["tacos", "burritos", "quesadillas"],
    "japanese": ["sushi", "ramen", "tempura"]
}

@app.get("/get_items/{cuisine}")
async def get_items(cuisine:AvailableCuisines):
    return food_items.get(cuisine)
