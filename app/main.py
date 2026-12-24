
import asyncio
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from app.database import (
    initialize_database,
    get_connection,
    get_all_websites
)
from app.models import WebsiteCreate
from app.monitor import check_website


async def monitoring_loop():
    while True:
        websites = get_all_websites()

        for website in websites:
            await asyncio.to_thread(check_website, website)

        await asyncio.sleep(30)


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    task = asyncio.create_task(monitoring_loop())

    yield

    task.cancel()

    try:
        await task
    except asyncio.CancelledError:
        pass


app = FastAPI(
    title="UptimeDoc",
    description="Self-hosted Website Uptime Monitoring Platform",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/", response_class=FileResponse)
def dashboard():
    html_file = Path(__file__).parent / "templates" / "index.html"
    return FileResponse(html_file)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "UptimeDoc"
    }


@app.post("/websites")
def add_website(website: WebsiteCreate):
    conn = get_connection()

    try:
        cursor = conn.execute(
            """
            INSERT INTO websites (name, url)
            VALUES (?, ?)
            """,
            (website.name, str(website.url))
        )

        conn.commit()

        return {
            "message": "Website added successfully",
            "id": cursor.lastrowid,
            "name": website.name,
            "url": str(website.url)
        }

    except Exception as error:
        conn.rollback()
        raise HTTPException(
            status_code=409,
            detail=f"Could not add website: {error}"
        )

    finally:
        conn.close()


@app.get("/websites")
def list_websites():
    return get_all_websites()


@app.post("/websites/{website_id}/check")
def manual_check(website_id: int):
    conn = get_connection()

    website = conn.execute(
        "SELECT * FROM websites WHERE id = ?",
        (website_id,)
    ).fetchone()

    conn.close()

    if not website:
        raise HTTPException(
            status_code=404,
            detail="Website not found"
        )

    return check_website(dict(website))


@app.get("/incidents")
def list_incidents():
    conn = get_connection()

    incidents = conn.execute(
        """
        SELECT incidents.*, websites.name, websites.url
        FROM incidents
        JOIN websites ON incidents.website_id = websites.id
        ORDER BY incidents.id DESC
        """
    ).fetchall()

    conn.close()

    return [dict(incident) for incident in incidents]

