import httpx
import time
from datetime import datetime, timezone

from app.database import get_connection


def check_website(website):
    url = website["url"]
    start_time = time.perf_counter()

    try:
        response = httpx.get(
            url,
            timeout=10,
            follow_redirects=True
        )

        response_time = round(
            (time.perf_counter() - start_time) * 1000, 2
        )

        status = "UP" if response.is_success else "DOWN"

    except httpx.HTTPError:
        response_time = round(
            (time.perf_counter() - start_time) * 1000, 2
        )
        status = "DOWN"

    checked_at = datetime.now(timezone.utc).isoformat()

    conn = get_connection()

    previous = conn.execute(
        "SELECT status FROM websites WHERE id = ?",
        (website["id"],)
    ).fetchone()

    old_status = previous["status"] if previous else "PENDING"

    conn.execute("""
        UPDATE websites
        SET status = ?, response_time = ?, last_checked = ?
        WHERE id = ?
    """, (status, response_time, checked_at, website["id"]))

    if old_status != status:
        conn.execute("""
            INSERT INTO incidents (website_id, status, timestamp)
            VALUES (?, ?, ?)
        """, (website["id"], status, checked_at))

    conn.commit()
    conn.close()

    return {
        "website": url,
        "status": status,
        "response_time": response_time,
        "last_checked": checked_at
    }
