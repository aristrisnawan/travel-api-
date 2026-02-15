# 🌍 Travel Destination API

Simple REST API built with FastAPI that provides a list of travel destinations and detailed information for each destination.

This API is designed to be used for a mobile or web travel application.

---

## 🚀 Features

- Get all destinations
- Get destination by ID
- JSON response
- Auto-generated API documentation (Swagger)

---

## 🛠 Tech Stack

- Python
- FastAPI
- Uvicorn

---

## 📌 API Endpoints

### GET /
Return welcome message.

### GET /destinations
Return list of travel destinations.

### GET /destinations/{id}
Return detail of a specific destination.

---

## 📄 Example Response

```json
{
  "id": 1,
  "name": "Bali Beach",
  "city": "Bali",
  "country": "Indonesia",
  "rating": 4.8,
  "description": "Beautiful tropical beach with white sand and clear water.",
  "image_url": "https://...",
  "latitude": -8.4095,
  "longitude": 115.1889
}
