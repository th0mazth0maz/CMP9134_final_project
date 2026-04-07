from fastapi import FastAPI

app = FastAPI()

# https://lctoan.medium.com/fastapi-by-a-python-beginner-1-0ebc3892d414 [accessed 10 March 2026]
@app.get("/")
async def root():
    return {"Hello": "World!"}