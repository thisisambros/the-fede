from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Network Reach API",
    description="API for network intelligence and CRM",
    version="0.1.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "message": "Network Reach API",
        "version": "0.1.0",
        "status": "operational"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


# TODO: Add routers
# from app.api import persons, connections, companies, personas, outreaches
# app.include_router(persons.router, prefix="/api/persons", tags=["persons"])
# app.include_router(connections.router, prefix="/api/connections", tags=["connections"])
# app.include_router(companies.router, prefix="/api/companies", tags=["companies"])
# app.include_router(personas.router, prefix="/api/personas", tags=["personas"])
# app.include_router(outreaches.router, prefix="/api/outreaches", tags=["outreaches"])
