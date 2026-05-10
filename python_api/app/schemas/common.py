from pydantic import BaseModel


class ErrorResponse(BaseModel):
    detail: str


def error_response(description: str) -> ErrorResponse:
    return {
        "description": description,
        "content": {"application/json": {"example": {"detail": description}}},
    }
