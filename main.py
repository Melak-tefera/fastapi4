from fastapi import FastAPI
from auth import register, login
from routers import users, dashboard, tasks, files

app= FastAPI(title="Some_practice")

app.include_router(register.router)
app.include_router(login.router)
app. include_router(users.router)
app. include_router(dashboard.router)
app.include_router(tasks.router)
app.include_router(files.router)

@app.get("/")
def home():
    return {"message": "API is running"}