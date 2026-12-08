from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tenancy_spot_placement import TenancySpotPlacementOrStr


class SpotPlacement(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone. For example, us-east-2a. [Spot Fleet only] To specify multiple Availability Zones,
    separate them using commas; for example, "us-east-2a, us-east-2b". Either AvailabilityZone or AvailabilityZoneId
    must be specified in the request, but not both."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the placement group."""

    tenancy: Optional[TenancySpotPlacementOrStr] = Field(default=UNSET, alias="Tenancy")
    """The tenancy of the instance (if the instance is running in a VPC). An instance with a tenancy of dedicated runs
    on single-tenant hardware. The host tenancy is not supported for Spot Instances."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone. For example, use2-az1. [Spot Fleet only] To specify multiple Availability Zones,
    separate them using commas; for example, "use2-az1, use2-bz1". Either AvailabilityZone or AvailabilityZoneId must be
    specified in the request, but not both."""


class SpotPlacementDict(TypedDict):
    availability_zone: NotRequired[str]
    group_name: NotRequired[str]
    tenancy: NotRequired[TenancySpotPlacementOrStr]
    availability_zone_id: NotRequired[str]
