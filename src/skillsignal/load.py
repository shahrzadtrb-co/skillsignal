import json
from pathlib import Path
from datetime import datetime
RUN_FORMAT = "%d.%m.%Y_%H.%M"
def load_run(folder) -> list:
    """Read every page file in one run folder and return all jobs in one list."""
    jobs = []
    #find files 
    for path in Path(folder).glob("page_*.json"):
        #read file as text 
        text = path.read_text(encoding="utf-8")
        #turn json into a python dict 
        data = json.loads(text)
        #add this page's jobs to the list
        jobs.extend(data["data"])
    return jobs
    

def latest_run(raw_folder) -> Path:
    """Return the newest run folder inside raw_folder"""
    runs =[]
    for folder in Path(raw_folder).iterdir():
        
        #read date and time from foler name
        try:
            run_time = datetime.strptime(folder.name, RUN_FORMAT)
        # skip anything not a run date
        except ValueError:
            continue
        # save time & folder together 
        runs.append((run_time,folder))

    # stop with an error if no folders were found
    if not runs:
        raise ValueError(f"No run folders found in {raw_folder}")
    
    # latest runtime returned
    return max(runs)[1]


if __name__ == "__main__":
    folder = latest_run("data/raw")
    jobs = load_run(folder)
    print(len(jobs), "jobs loaded from", folder)