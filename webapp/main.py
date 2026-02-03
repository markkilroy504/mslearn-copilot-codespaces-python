import os
import base64
from typing import Union
import hashlib
from os.path import dirname, abspath, join
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

current_dir = dirname(abspath(__file__))
static_path = join(current_dir, "static")

app = FastAPI()
app.mount("/ui", StaticFiles(directory=static_path), name="ui")


class Body(BaseModel):
    length: Union[int, None] = 20


class Submission(BaseModel):
    user_text: str


class TextPayload(BaseModel):
    text: str


@app.get('/')
def root():
    html_path = join(static_path, "index.html")
    return FileResponse(html_path)


@app.post('/generate')
def generate(body: Body):
    """
    Generate a pseudo-random token ID of twenty characters by default. Example POST request body:

    {
        "length": 20
    }
    """
    string = base64.b64encode(os.urandom(64))[:body.length].decode('utf-8')
    return {'token': string}


@app.post('/submit_json')
def submit_json(submission: Submission):
    """Accepts a JSON body matching `Submission` and echoes it back."""
    return {'received': submission.dict()}


@app.post('/checksum')
def checksum(payload: TextPayload):
    """Return a SHA-256 checksum (hex) of the provided `text` field."""
    digest = hashlib.sha256(payload.text.encode('utf-8')).hexdigest()
    return {'checksum': digest}