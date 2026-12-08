from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityReservationStatus(SdkBaseModel):
    capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationId")
    """The ID of the Capacity Reservation."""

    total_capacity: Optional[int] = Field(default=UNSET, alias="TotalCapacity")
    """The combined amount of Available and Unavailable capacity in the Capacity Reservation."""

    total_available_capacity: Optional[int] = Field(default=UNSET, alias="TotalAvailableCapacity")
    """The remaining capacity. Indicates the amount of resources that can be launched into the Capacity Reservation."""

    total_unavailable_capacity: Optional[int] = Field(default=UNSET, alias="TotalUnavailableCapacity")
    """The used capacity. Indicates that the capacity is in use by resources that are running in the Capacity
    Reservation."""


class CapacityReservationStatusDict(TypedDict):
    capacity_reservation_id: NotRequired[str]
    total_capacity: NotRequired[int]
    total_available_capacity: NotRequired[int]
    total_unavailable_capacity: NotRequired[int]
