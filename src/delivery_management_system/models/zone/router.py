from fastapi import APIRouter, Depends, status

from delivery_management_system.models.zone.schema import ZoneResponse
from delivery_management_system.models.zone.service import ZoneService
from delivery_management_system.core.dependencies import get_zone_service


router = APIRouter(
    prefix="/zones",
    tags=["Zones"]
)

@router.get(
    "/",
    response_model=list[ZoneResponse],
    status_code=status.HTTP_200_OK,
    summary="Retrieve all delivery zones",
    description="Retrieve all delivery zones with optional pagination.",
    response_description="List of delivery zones.",
    # responses={
    #     200: "description": "Zones retrieved successfully.",
    #     500: "description": "Internal server error."
    # }
)
def get_zones(
    offset: int = 0,
    limit: int = 100,
    zone_service: ZoneService = Depends(get_zone_service)
):
    return zone_service.get_zones(
        offset=offset,
        limit=limit
    )
