from fastapi import FastAPI
from routes import emails, track, dashboard, users

app = FastAPI(title="Email Tracking System")

app.include_router(users.router)
app.include_router(emails.router)
app.include_router(track.router)
app.include_router(dashboard.router)

@app.get("/")
def root():
    return {"message": "Email Tracking System is running 🚀"}
