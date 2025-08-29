from fastapi import FastAPI, Request, Query
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from huggingface_hub import list_models

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(
    request: Request,
    search: str = Query("text-classification", description="Search term or task"),
    limit: int = Query(10, description="Number of models to fetch per page"),
    page: int = Query(1, description="Page number")
):
    # Calculate skip for pagination
    skip = (page - 1) * limit

    # Get models generator
    models_gen = list_models(
        filter=search,
        full=True,
        sort="downloads",
        direction=-1
    )

    # Convert generator to list so we can slice
    all_models = list(models_gen)
    paginated = all_models[skip: skip + limit]

    model_data = [
        {
            "id": m.modelId,
            "downloads": m.downloads,
            "likes": m.likes,
            "lastModified": m.lastModified.isoformat() if m.lastModified else "N/A",
            "pipeline_tag": m.pipeline_tag,
        }
        for m in paginated
    ]

    return templates.TemplateResponse("index.html", {
        "request": request,
        "models": model_data,
        "search": search,
        "page": page
    })
