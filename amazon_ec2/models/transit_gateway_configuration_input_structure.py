from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransitGatewayConfigurationInputStructure(SdkBaseModel):
    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the Transit Gateway to associate with the Client VPN endpoint."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The Availability Zone names for the Transit Gateway association. You can specify up to the maximum number of
    Availability Zones supported by the Transit Gateway. You cannot specify both AvailabilityZones and
    AvailabilityZoneIds."""

    availability_zone_ids: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZoneIds")
    """The Availability Zone IDs for the Transit Gateway association. You can specify up to the maximum number of
    Availability Zones supported by the Transit Gateway. You cannot specify both AvailabilityZones and
    AvailabilityZoneIds."""


class TransitGatewayConfigurationInputStructureDict(TypedDict):
    transit_gateway_id: NotRequired[str]
    availability_zones: NotRequired[list[str]]
    availability_zone_ids: NotRequired[list[str]]
