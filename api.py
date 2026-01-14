from fastapi import FastAPI, HTTPException, Query
import billboard

app = FastAPI(title="Billboard Charts API")


def _serialize_entry(entry):
    return {
        "rank": entry.rank,
        "title": entry.title,
        "artist": entry.artist,
        "weeks": entry.weeks,
        "lastPos": entry.lastPos,
        "peakPos": entry.peakPos,
        "isNew": entry.isNew,
        "image": entry.image
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/chart/{chart_name}")
def get_chart(
    chart_name: str,
    date: str | None = Query(default=None, description="YYYY-MM-DD"),
    year: str | None = Query(default=None, description="YYYY")
):
    try:
        chart = billboard.ChartData(chart_name, date=date, year=year)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    return {
        "name": chart.name,
        "title": chart.title,
        "date": chart.date,
        "previousDate": chart.previousDate,
        "nextDate": chart.nextDate,
        "entries": [_serialize_entry(entry) for entry in chart]
    }
