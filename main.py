from fastapi import FastAPI, HTTPException
import requests

app = FastAPI()

@app.get('/hello')
def hello():
    return {"Hello my friend"}



@app.get('/howareyou')
def how_are_you():
    return{"Hello my friend, how are you?"}


@app.get("/developer/{username}")
def get_developer_profile(username: str):
    github_url = f"https://api.github.com/users/{username}"

    response = requests.get(github_url)

    if response.status_code == 404:
        raise HTTPException(404, "Github profile does not exist")

    data = response.json()

    clean_profile = {
        "name":data.get("name"),
        "bio": data.get("bio"),
        "public_repos": data.get("public_repos"),
        "followers": data.get("followers")
    }

    return clean_profile