# utils.py
import requests

def fetch_models():
    url = "https://huggingface.co/api/models"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return []
