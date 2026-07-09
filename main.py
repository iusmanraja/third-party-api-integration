from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()


@app.get("/posts")
def get_posts():
    url = "https://jsonplaceholder.typicode.com/posts"
    response = requests.get(url)

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="Page Not Found")
    
    return response.json()

# Post By id

@app.get("/posts/{post_id}")
def get_post(post_id: int):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    response = requests.get(url)

    if response.status_code != 200:
        raise HTTPException(status_code=404, detail="Page Not Found")
    
    return response.json()