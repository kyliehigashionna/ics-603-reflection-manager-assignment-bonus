from fasthtml.common import *
from components.add_reflection import add_reflection_form, create_reflection
from components.view_reflections import view_reflections
from components.single_reflection import single_reflection

app = FastHTML()

@app.get("/reflections/")
async def reflections(tab: str = "add", id: int = None, user_id: str = None):
    selected_user_id = None
    if user_id and user_id != "all":
        selected_user_id = int(user_id)
    tabs = Div(
        A("Add Reflection", href="/reflections/?tab=add", 
          style=f"padding: 10px 20px; border: 1px solid #ccc; text-decoration: none; {'background: #007bff; color: white;' if tab == 'add' and not id else 'background: #f0f0f0; color: #333;'}"),
        A("View Reflections", href="/reflections/?tab=view", 
          style=f"padding: 10px 20px; border: 1px solid #ccc; text-decoration: none; {'background: #007bff; color: white;' if tab == 'view' or id else 'background: #f0f0f0; color: #333;'}"),
        style="margin-bottom: 20px;"
    )
    
    if tab == "add":
        content = add_reflection_form()
    elif id:
        content = await single_reflection(id)
    else:
        content = await view_reflections(selected_user_id)
    
    return Title("Reflections"), Main(tabs, content)

@app.post("/reflections/create")
async def create(title: str, text: str, user_id: int):
    return await create_reflection(title, text, user_id)

if __name__ == "__main__":
    serve(port=8000)