from fasthtml.common import *
import httpx
from datetime import datetime

API_BASE = "http://localhost:9000"

USERS = [
    {"id": 1, "first_name": "John", "email": "john@test.com"},
    {"id": 2, "first_name": "Jane", "email": "jane@test.com"}
]

def add_reflection_form():
    user_select = Select(
        name="user_id",
        *[Option(u["first_name"], value=str(u["id"])) for u in USERS]
    )
        
    return Main(
        Form(            
            Label("User:"), Br(),
            user_select, Br(),
            Label("Title:"), Br(),
            Input(name="title", required=True), Br(),
            Label("Text:"), Br(),
            Textarea(name="text", rows="10", required=True), Br(),
            Button("Submit", type="submit"),
            action="/reflections/create",
            method="post"
        )
    )
    
    
async def create_reflection(title: str, text: str, user_id: int):
    user_id = int(user_id)
    async with httpx.AsyncClient() as client:
        classify_response = await client.post(
            f"{API_BASE}/api/reflections/classify",
            json={
                "title": title,
                "text": text,
                "timestamp": datetime.now().isoformat(),
                "user_id": user_id 
            }
        )
        topics = classify_response.json()["topics"]
        
        await client.post(
            f"{API_BASE}/api/reflections",
            json={
                "title": title,
                "text": text,
                "timestamp": datetime.now().isoformat(),
                "topics": topics,
                "user_id": user_id 
            }
        )
    
    return RedirectResponse("/reflections/?tab=add", status_code=303)