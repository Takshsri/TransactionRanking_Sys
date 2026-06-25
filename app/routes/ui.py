from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

router = APIRouter()

templates = Jinja2Templates(
    directory="app/templates"
)


@router.get("/")
def home(request: Request):

    return templates.TemplateResponse(
    request=request,
    name="index.html"
)


@router.get("/summary-page")
def summary_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="summary.html"
    )


@router.get("/ranking-page")
def ranking_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="ranking.html"
    )