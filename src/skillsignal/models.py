from datetime import datetime

from pydantic import BaseModel, ValidationError

#definition of one job in project
class Listing(BaseModel):
    """One job listing from the Arbeitnow API."""

    slug: str
    remote: bool
    created_at: datetime
    title: str
    company_name: str
    location: str
    url: str
    description: str
    tags: list[str]
    job_types: list[str]
    
    
def validate_all(jobs: list[dict]) -> tuple[list[Listing], list[dict]]:
    """Validate every job; return the good listings and the failures."""
    valid = []
    failed = []
    for job in jobs:
        try:
            valid.append(Listing.model_validate(job))
        except ValidationError as error:
            failed.append({"slug": job.get("slug"), "error": str(error)})
    return valid, failed


if __name__ == "__main__":
    #import the loaded data from previous run
    from skillsignal.load import latest_run, load_run

    jobs = load_run(latest_run("data/raw"))

    # validate every job: good ones in valid, broken ones in failed
    valid, failed = validate_all(jobs)
    print(len(valid), "valid,", len(failed), "failed, out of", len(jobs))

    # show the first 3 failures, if there are any
    for item in failed[:3]:
        print(item["slug"], item["error"])

    # copy the first job so jobs[0] stays unchanged
    broken = dict(jobs[0])
    # remove title to fake a broken API response
    del broken["title"]

    # validating broken data should fail
    try:
        Listing.model_validate(broken)
    # catch the error and show which field failed
    except ValidationError as error:
        print(error)


   