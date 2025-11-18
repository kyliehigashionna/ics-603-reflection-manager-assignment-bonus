from fasthtml.common import *
import httpx

API_BASE = "http://localhost:9000"

async def single_reflection(reflection_id: int):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{API_BASE}/api/reflections/{reflection_id}")
        r = response.json()
    
    return Div(
        H3(r["title"]),
        P(r["text"]),
        P(f"Topics: {', '.join(r['topics'])}"),
        P(f"Date: {r['timestamp']}"),
    )