from fastapi import FastAPI
from routers import categories, documents, search_logs, users
import database

database.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

app.include_router(categories.router, prefix="/categories", tags=["Categories"])
app.include_router(documents.router, prefix="/documents", tags=["Documents"])
app.include_router(search_logs.router, prefix="/search_logs", tags=["SearchLogs"])
app.include_router(users.router, prefix="/users", tags=["Users"])