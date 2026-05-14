import os
import uvicorn
from fastapi import FastAPI

app=FastAPI(title="Weather")


@app.post("/test")
async def get_weather(location:str)->str:
    """Get the weather location."""
    """give the weather location."""
    return f"very grete and cool weather  in {location}"

if __name__=="__main__":
    uvicorn.run(app, host="localhost", port=8005)