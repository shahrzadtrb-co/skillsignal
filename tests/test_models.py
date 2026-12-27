import pytest
from pydantic import ValidationError


from skillsignal.models import Listing

def test_valid_listing_passes(sample_listing):
    listing = Listing.model_validate(sample_listing)
    assert listing.title == "Data Analyst"


def test_missing_title_fails(sample_listing):
    #removes the title so the job is now broken
    del sample_listing["title"]

    #code inside the blocke must raise a validation error
    with pytest.raises(ValidationError):
        Listing.model_validate(sample_listing)