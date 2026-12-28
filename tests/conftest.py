import pytest

@pytest.fixture
def sample_listing():
    return {
        "slug": "data_analyst-berlin-1",
        "remote" : True,
        "created_at": 1764547200,
        "title":"Data Analyst",
        "company_name": "Google",
        "location": "berlin",
        "url": "https://google.com/jobs/data_analyst-berlin-1",
        "description": "Analyze data to provide insights and support decision-making.",
        "tags": ["data", "analytics", "python"],
        "job_types": ["full-time", "contract"]
        
    }