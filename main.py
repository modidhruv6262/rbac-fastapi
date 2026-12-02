from fastapi import FastAPI

app = FastAPI(title = "Initial")

@app.get("/check")
def check():
    return {"status": "good"}