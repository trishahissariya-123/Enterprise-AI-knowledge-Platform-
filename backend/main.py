from fastapi import FastAPI
app=FastAPI(title="Enterprise AI knowledge platform",
            version="1.0.0")

@app.get("/")
def home():
   return {
      "message": "Enterpise AI knowledge platform is running"
   }
