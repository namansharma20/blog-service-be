from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.models import user
from app.routers import user as user_router
from app.routers import auth as auth_router

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Register routers
app.include_router(user_router.router)
app.include_router(auth_router.router)

@app.get("/")
def root():
    return {"message": "Blog API is running 🚀"}
