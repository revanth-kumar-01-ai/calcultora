from fastapi import APIRouter, Depends, HTTPException, status

from app.schemas.addition import AdditionRequest, AdditionResponse
from app.services.calculator import CalculatorService

router = APIRouter(tags=["additions"])


def get_calculator_service() -> CalculatorService:
    return CalculatorService()


@router.post(
    "/additions",
    response_model=AdditionResponse,
    status_code=status.HTTP_200_OK,
)
def add_numbers(
    request: AdditionRequest,
    calculator: CalculatorService = Depends(get_calculator_service),
) -> AdditionResponse:
    try:
        result = calculator.add(request.a, request.b)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return AdditionResponse(result=result)
