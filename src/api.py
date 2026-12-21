from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.service import (
    submit_claim,
    NotFound,
    NotAllowed,
    MissingInformation
)

app = FastAPI(title="Campus Lost & Found API")

DATABASE_PATH = "campus_lost_found.db"


class ClaimRequest(BaseModel):
    student_id: int
    found_item_id: int
    supporting_information: str


@app.post("/claims", status_code=201)
def create_claim(request: ClaimRequest):
    try:
        claim = submit_claim(
            DATABASE_PATH,
            request.student_id,
            request.found_item_id,
            request.supporting_information
        )
        return claim

    except MissingInformation as error:
        raise HTTPException(status_code=400, detail=str(error))

    except NotFound as error:
        raise HTTPException(status_code=404, detail=str(error))

    except NotAllowed as error:
        raise HTTPException(status_code=409, detail=str(error))