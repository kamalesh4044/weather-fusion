from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from api.predictor import get_live_forecast

app = FastAPI(title="Weather Forecast Fusion API")

app.mount("/static", StaticFiles(directory="api/static"), name="static")
templates = Jinja2Templates(directory="api/templates")

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse(request=request, name="index.html")

@app.get("/forecast/html", response_class=HTMLResponse)
async def forecast_page(request: Request):
    return templates.TemplateResponse(request=request, name="forecast.html")

@app.get("/live-forecast", response_class=JSONResponse)
async def live_forecast(city: str = "London"):
    result = get_live_forecast(city=city)
    return JSONResponse(content=result)
