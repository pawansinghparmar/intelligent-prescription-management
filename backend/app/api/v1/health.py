from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/", summary="Welcome")
async def root():
    return {"message": "Welcome to Intelligent Prescription Management API"}


@router.get("/health", summary="Health Check")
async def health_check():
    return {"status": "healthy"}
