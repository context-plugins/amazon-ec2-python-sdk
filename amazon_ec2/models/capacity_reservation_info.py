from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tenancy_capacity_reservation_info import TenancyCapacityReservationInfoOrStr


class CapacityReservationInfo(SdkBaseModel):
    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type for the Capacity Reservation."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone for the Capacity Reservation."""

    tenancy: Optional[TenancyCapacityReservationInfoOrStr] = Field(default=UNSET, alias="Tenancy")
    """The tenancy of the Capacity Reservation."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone."""


class CapacityReservationInfoDict(TypedDict):
    instance_type: NotRequired[str]
    availability_zone: NotRequired[str]
    tenancy: NotRequired[TenancyCapacityReservationInfoOrStr]
    availability_zone_id: NotRequired[str]
