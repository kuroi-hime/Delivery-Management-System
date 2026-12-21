from delivery_management_system.models.zone.model import Zone
from delivery_management_system.models.zone.schema import (
    ZoneResponse,
    ZoneCreate,
    ZoneUpdate,
)


class ZoneMapper:

    @staticmethod
    def zone_to_response(zone: Zone)->ZoneResponse:
        return ZoneResponse(
            id=zone.id,
            nom=zone.nom,
            code_postal=zone.code_postal
        )

    @staticmethod
    def response_to_zone(zone_response: ZoneResponse)->Zone:
        return Zone(
            id=zone_response.id,
            nom=zone_response.nom,
            code_postal=zone_response.code_postal
        )

    @staticmethod
    def create_to_zone(zone_create: ZoneCreate)->Zone:
        return Zone(
            nom=zone_create.nom,
            code_postal=zone_create.code_postal,
        )

    @staticmethod
    def update_to_zone(zone: Zone, zone_update: ZoneUpdate)->Zone:
        data = zone_update.model_dump(
            exclude_unset=True
        )
        for key, value in data.items():
            setattr(zone, key, value)

        return zone