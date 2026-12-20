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
    
    


if __name__ == "__main__":
    #import the loaded data from previous run
    from skillsignal.load import latest_run, load_run

    jobs = load_run(latest_run("data/raw"))

    #validate the raw data from api file in case of corrupted data in api
    listing = Listing.model_validate(jobs[0])
    #catching
    print(listing.title, listing.created_at)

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


   