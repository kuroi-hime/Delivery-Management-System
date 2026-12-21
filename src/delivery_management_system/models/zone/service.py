# from typing import List
# from fastapi import HTTPException
# from starlette import status
# from uuid import UUID
# from delivery_management_system.models.zone.mapper import ZoneMapper
# from delivery_management_system.models.zone.model import Zone
# from delivery_management_system.models.zone.schema import (
#     ZoneCreate,
#     ZoneUpdate,
#     ZoneResponse
# )
# from delivery_management_system.models.zone.repository import ZoneRepository
#
#
# class ZoneService:
#     def __init__(self, zone_repository: ZoneRepository):
#         self.zone_repository = zone_repository
#
#     def get_zone_by_id(self, zone_id: UUID)->ZoneResponse:
#         zone = self.zone_repository.get_by_id(zone_id)
#         if not zone:
#             raise HTTPException(
#                 status_code=status.HTTP_404_NOT_FOUND,
#                 detail="Zone not found"
#             )
#         return ZoneMapper.zone_to_response(zone)
#
#     def get_zone_by_name(self, zone_name: str)->ZoneResponse:
#         zone = self.zone_repository.get_by_name(zone_name)
#         if not zone:
#             raise HTTPException(
#                 status_code=status.HTTP_404_NOT_FOUND,
#                 detail="Zone not found"
#             )
#         return ZoneMapper.zone_to_response(zone)
#
#     def get_zones_by_code(self, zone_code: str)->List[ZoneResponse]:
#         zones = self.zone_repository.get_by_code(zone_code)
#         return [ZoneMapper.zone_to_response(zone) for zone in zones]
#
#     def get_zones(self, offset: int|None, limit: int|None) -> List[ZoneResponse]:
#         zones = self.zone_repository.get_all(offset, limit)
#         zones_response = []
#         for zone in zones:
#             zones_response.append(ZoneMapper.zone_to_response(zone))
#         return zones_response
#
#     def add_zone(self, zone_create: ZoneCreate)->ZoneResponse:
#         try:
#             self.get_zone_by_name(
#                 zone_create.nom
#             )
#             raise HTTPException(
#                 status_code=status.HTTP_409_CONFLICT,
#                 detail=f"Zone with name {zone_create.nom} already exist"
#             )
#         except HTTPException as e:
#             if e.status_code == status.HTTP_404_NOT_FOUND:
#                 zone = ZoneMapper.create_to_zone(zone_create)
#                 try:
#                     self.zone_repository.add(zone)
#                     self.zone_repository.commit()
#                     return ZoneMapper.zone_to_response(zone)
#                 except Exception as e:
#                     self.zone_repository.rollback()
#                     raise HTTPException(
#                         status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#                         detail=f"Zone not saved : {e}"
#                     )
#         except Exception as e:
#             raise HTTPException(
#                 status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#                 detail=f"Zone not saved : {e}"
#             )
#
#     def update_zone(self, zone_id: UUID, new_zone: ZoneUpdate)->ZoneResponse:
#         try:
#             zone = ZoneMapper.response_to_zone(
#                 self.get_zone_by_id(zone_id)
#             )
#             new_zone = ZoneMapper.update_to_zone(zone, new_zone)
#             try:
#                 self.zone_repository.update(new_zone)
#                 self.zone_repository.commit()
#                 return ZoneMapper.zone_to_response(new_zone)
#             except Exception as e:
#                 self.zone_repository.rollback()
#                 raise HTTPException(
#                     status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#                     detail=f"Zone not updated : {e}"
#                 )
#         except HTTPException as e:
#
#
#     def delete_zone(self, zone_id: int):
#         zone = self.get_zone_by_id(zone_id)
#         self.zone_repository.delete(zone)


from uuid import UUID

from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from starlette import status

from delivery_management_system.models.zone.mapper import ZoneMapper
from delivery_management_system.models.zone.model import Zone
from delivery_management_system.models.zone.schema import (
    ZoneCreate,
    ZoneUpdate,
    ZoneResponse,
)
from delivery_management_system.models.zone.repository import ZoneRepository


class ZoneService:
    def __init__(self, zone_repository: ZoneRepository):
        self.zone_repository = zone_repository

    # Helper: retrieve a Zone model or raise 404
    def _get_zone_or_404(self, zone_id: UUID) -> Zone:
        zone = self.zone_repository.get_by_id(zone_id)

        if zone is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Zone not found",
            )

        return zone

    # GET zone by ID
    def get_zone_by_id(self, zone_id: UUID) -> ZoneResponse:
        zone = self._get_zone_or_404(zone_id)
        return ZoneMapper.zone_to_response(zone)

    # GET zone by name
    def get_zone_by_name(self, zone_name: str) -> ZoneResponse:
        zone = self.zone_repository.get_by_name(zone_name)

        if zone is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Zone not found",
            )

        return ZoneMapper.zone_to_response(zone)

    # GET zones by postal code
    def get_zones_by_code(self, zone_code: str) -> list[ZoneResponse]:
        zones = self.zone_repository.get_by_code(zone_code)

        return [
            ZoneMapper.zone_to_response(zone)
            for zone in zones
        ]

    # GET all zones
    def get_zones(
        self,
        offset: int | None = None,
        limit: int | None = None,
    ) -> list[ZoneResponse]:

        zones = self.zone_repository.get_all(offset, limit)

        return [
            ZoneMapper.zone_to_response(zone)
            for zone in zones
        ]

    # POST: create a zone
    def add_zone(self, zone_create: ZoneCreate) -> ZoneResponse:

        # Check if the zone name already exists
        existing_zone = self.zone_repository.get_by_name(zone_create.nom)

        if existing_zone is not None:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"Zone with name '{zone_create.nom}' already exists",
            )

        zone = ZoneMapper.create_to_zone(zone_create)

        try:
            self.zone_repository.add(zone)
            self.zone_repository.commit()

            return ZoneMapper.zone_to_response(zone)

        except IntegrityError as e:
            self.zone_repository.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="A zone with this name already exists",
            ) from e

        except Exception as e:
            self.zone_repository.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="An error occurred while saving the zone",
            ) from e

    # PATCH: update a zone
    def update_zone(
        self,
        zone_id: UUID,
        zone_update: ZoneUpdate,
    ) -> ZoneResponse:

        # Retrieve the existing Zone model
        zone = self._get_zone_or_404(zone_id)

        # Get only the fields provided by the client
        update_data = zone_update.model_dump(exclude_unset=True)

        if not update_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No fields provided for update",
            )

        # Database fields cannot be null
        if any(value is None for value in update_data.values()):
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail="Zone fields cannot be null",
            )

        # Check name uniqueness, excluding the current zone
        new_name = update_data.get("nom")

        if new_name is not None:
            existing_zone = self.zone_repository.get_by_name(new_name)

            if existing_zone is not None and existing_zone.id != zone.id:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail=f"Zone with name '{new_name}' already exists",
                )

        # Apply the changes
        zone = ZoneMapper.update_to_zone(zone, zone_update)

        try:
            zone = self.zone_repository.update(zone)
            self.zone_repository.commit()

            return ZoneMapper.zone_to_response(zone)

        except IntegrityError as e:
            self.zone_repository.rollback()
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="A zone with this name already exists",
            ) from e

        except Exception as e:
            self.zone_repository.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="An error occurred while updating the zone",
            ) from e

    # DELETE: delete a zone
    def delete_zone(self, zone_id: UUID) -> None:

        zone = self._get_zone_or_404(zone_id)

        try:
            self.zone_repository.delete(zone)
            self.zone_repository.commit()

        except Exception as e:
            self.zone_repository.rollback()
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="An error occurred while deleting the zone",
            ) from e
