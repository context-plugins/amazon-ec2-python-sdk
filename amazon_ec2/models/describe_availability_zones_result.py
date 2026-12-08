from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .availability_zone import AvailabilityZone, AvailabilityZoneDict


class DescribeAvailabilityZonesResult(SdkBaseModel):
    availability_zones: Optional[list[AvailabilityZone]] = Field(default=UNSET, alias="AvailabilityZones")
    """Information about the Availability Zones, Local Zones, and Wavelength Zones."""


class DescribeAvailabilityZonesResultDict(TypedDict):
    availability_zones: NotRequired[list[AvailabilityZoneDict]]
