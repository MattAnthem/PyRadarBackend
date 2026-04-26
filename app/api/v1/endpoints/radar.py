from fastapi import APIRouter

router = APIRouter()

@router.get("/value")
async def get_radar_value(lat: float, lon: float):
    """
    Simulate fetching radar data based on latitude and longitude.
    In a real application, this would involve querying a database or an external API.
    """
    # For demonstration purposes, return a dummy radar value based on the input coordinates
    return {
        "lat": lat,
        "lon": lon,
        "value": 34.5  # Dummy radar value
    }