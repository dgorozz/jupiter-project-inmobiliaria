from google import genai
from fastapi import FastAPI
from fastapi.responses import Response, JSONResponse
from pydantic import BaseModel
import uvicorn


import os
import json

from dotenv import load_dotenv

load_dotenv()

client = genai.Client()

system_prompt_filepath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "system-prompt.md")
with open(system_prompt_filepath, "r") as f:
    system_prompt = f.read()


def extract_data(user_input):

    prompt = f"{system_prompt}\n\nUsuario:\n{user_input}"

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config={
            "response_mime_type": "application/json",
            "temperature": 0,
        },
        contents=prompt
    )

    data = json.loads(response.text)

    return data


class UserInput(BaseModel):
    text: str


app = FastAPI()


@app.get("/")
def index():
    return JSONResponse(
        content={
            "Hola": "esto es un microservicio para el procesamiento de input del usuario. Haz un POST a /extract con un input para que te devuelva los datos estructurados."},
        status_code=200,
    )


@app.post("/extract")
def extract(user_input: UserInput):
    raw_text = user_input.text
    extracted_data = extract_data(raw_text)
    return JSONResponse(content=extracted_data, status_code=200)


if __name__ == "__main__":
    uvicorn.run(app=app, host="0.0.0.0", port=8000)
