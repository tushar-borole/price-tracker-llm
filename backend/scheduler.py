from apscheduler.schedulers.background import BackgroundScheduler
from backend.db import get_watches
from backend.playwright_worker import extract_content
from backend.ollama_worker import extract_with_llm
import asyncio

scheduler = BackgroundScheduler()

# Example job

def run_watch_job(watch):
    url = watch['url']
    selector = watch['selector']
    keyword = watch['keyword']
    type_ = watch['type']
    interval = watch['interval']
    # Extraction
    content = asyncio.run(extract_content(url, selector))
    if selector and not content:
        # Fallback to LLM
        prompt = f"Extract {type_} info for keyword '{keyword}' from this page."
        content = extract_with_llm(content, prompt)
    # TODO: Save result to DB, compare with previous, log

# Schedule all watches

def schedule_all_watches():
    watches = get_watches()
    for watch in watches:
        # Map interval to seconds
        interval_map = {'15min': 900, 'hourly': 3600, 'daily': 86400}
        seconds = interval_map.get(watch['interval'], 3600)
        scheduler.add_job(run_watch_job, 'interval', seconds=seconds, args=[watch])

scheduler.start()
