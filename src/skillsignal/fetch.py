#for dowloading json files from the Arbeitnow API
import logging 
import httpx
from pathlib import Path
import json
import time 
from datetime import datetime
#fixed arbeitnow api for this project
API_URL = "https://www.arbeitnow.com/api/job-board-api"

TIMEOUT_SEC = 10
MAX_PAGES = 41

#creates the logger
logger = logging.getLogger(__name__)

        
def fetch_page(page: int) -> dict:
    """Download one page of the Arbeitnow job board and return it as a dict."""
    try:
        response = httpx.get(API_URL, params={"page": page}, timeout=TIMEOUT_SEC)
        response.raise_for_status()
        data = response.json()
    except httpx.HTTPError as error:
        logger.error("Fetching page %s failed: %s", page, error)
        raise
    except json.JSONDecodeError as error:
        logger.error("Page %s is not valid JSON: %s", page, error)
        raise
    logger.info("fetched page %s", page)

    return data

def save_page(page:int, data:dict , folder ):
    """save one fetched page as a JSON file in folder and return its path"""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)

    #add filename to folder path
    path = folder /f"page_{page}.json"

    #turn dict into json text
    #ensure_ascii keeps german letters readable
    path.write_text(json.dumps(data,ensure_ascii=False, indent=2), encoding="utf-8")
    
    logger.info("saved page %s to %s", page, path)

    return path

def fetch_all(folder):
    start_page = 1
    page_num = start_page
    
    while True:
        data =fetch_page(page_num)
        save_page(page_num,data,folder)
       
       #if API says there is no next page stop
        if data["links"]["next"] is None:
            break
        #avoid over scraping too many pages 
        if page_num >= MAX_PAGES:
            logger.info("reached max pages %s, stopping", MAX_PAGES)
            break
             
        time.sleep(3)
        page_num +=1

    return page_num
    

if __name__=='__main__':
    logging.basicConfig(level=logging.INFO)
    run_folder = Path("data/raw") / datetime.now().strftime("%d.%m.%Y_%H.%M")
    pages =fetch_all(run_folder)
    print(pages, "pages saved to", run_folder)    

