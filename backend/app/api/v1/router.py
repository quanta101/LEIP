from fastapi import APIRouter


api_router = APIRouter()


@api_router.get("/", tags=["System"])
async def api_root():
    return {
        "message": "Welcome to the LEIP API",
        "version": "v1",
        "status": "operational",
    }