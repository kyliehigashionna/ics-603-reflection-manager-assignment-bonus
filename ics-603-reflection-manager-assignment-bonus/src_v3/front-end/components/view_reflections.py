from fasthtml.common import *
import httpx

API_BASE = "http://localhost:9000"

USERS = [
    {"id": 1, "first_name": "John", "email": "john@test.com"},
    {"id": 2, "first_name": "Jane", "email": "jane@test.com"}
]

async def view_reflections(selected_user_id: int = None):
    query = f"?user_id={selected_user_id}" if selected_user_id else ""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{API_BASE}/api/reflections{query}")
        reflections = response.json()
    
    user_select = Form(
        Label("Select User:"), Br(),
        Select(
            Option("All", value="all", selected=(selected_user_id is None)), 
            *[
                Option(f"{u['first_name']}", value=str(u["id"]), selected=(u["id"] == selected_user_id))
                for u in USERS
            ],
            name="user_id",
            onchange="this.form.submit()"
        ),
        Input(type="hidden", name="tab", value="view"),
        method="get",
        action="/reflections/"
    )
    
    user_dict = {u["id"]: u["first_name"] for u in USERS}
    reflection_rows = [
        Tr(
            Td(A(r["title"], href=f"/reflections/?tab=view&id={r['id']}")),
            Td(", ".join(r["topics"])),
            Td(r["timestamp"]),
            Td(user_dict.get(r["user_id"], "Unknown"))
        )
        for r in reflections
    ]
    
    return Main(
        user_select, 
        Table(
            Tr(Th("Title"), Th("Topics"), Th("Date"), Th("User")),
            *reflection_rows
        )
    )
    