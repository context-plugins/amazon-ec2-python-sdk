from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransitGatewayConfigurationDescribeEndpointStructure(SdkBaseModel):
    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the Transit Gateway."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the Transit Gateway attachment."""

    availability_zones: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZones")
    """The Availability Zone names for the Transit Gateway association."""

    availability_zone_ids: Optional[list[str]] = Field(default=UNSET, alias="AvailabilityZoneIds")
    """The Availability Zone IDs for the Transit Gateway association."""


class TransitGatewayConfigurationDescribeEndpointStructureDict(TypedDict):
    transit_gateway_id: NotRequired[str]
    transit_gateway_attachment_id: NotRequired[str]
    availability_zones: NotRequired[list[str]]
    availability_zone_ids: NotRequired[list[str]]
