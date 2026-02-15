from fastapi import FastAPI, HTTPException
from typing import List

app = FastAPI(
    title="Travel Destination API",
    description="Simple GET API for travel destinations",
    version="1.0.0"
)

destinations = [
    {
        "id": 1,
        "name": "Bali Beach",
        "city": "Bali",
        "country": "Indonesia",
        "rating": 4.8,
        "description": "Beautiful tropical beach with white sand and clear water.",
        "image_url": "https://images.unsplash.com/photo-1507525428034-b723cf961d3e",
        "latitude": -8.4095,
        "longitude": 115.1889
    },
    {
        "id": 2,
        "name": "Borobudur Temple",
        "city": "Yogyakarta",
        "country": "Indonesia",
        "rating": 4.9,
        "description": "Largest Buddhist temple in the world and UNESCO heritage site.",
        "image_url": "https://images.unsplash.com/photo-1589394815804-964ed0be2eb5",
        "latitude": -7.6079,
        "longitude": 110.2038
    },
    {
        "id": 3,
        "name": "Mount Fuji",
        "city": "Honshu",
        "country": "Japan",
        "rating": 4.7,
        "description": "Iconic mountain of Japan, popular for hiking and sightseeing.",
        "image_url": "https://images.unsplash.com/photo-1501785888041-af3ef285b470",
        "latitude": 35.3606,
        "longitude": 138.7274
    }
]

@app.get("/")
def root():
    return {"message": "Welcome to Travel Destination API"}

@app.get("/destinations", response_model=List[dict])
def get_destinations():
    return destinations

@app.get("/destinations/{destination_id}")
def get_destination(destination_id: int):
    for destination in destinations:
        if destination["id"] == destination_id:
            return destination
    raise HTTPException(status_code=404, detail="Destination not found")
