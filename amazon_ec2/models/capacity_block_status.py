from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_status import CapacityReservationStatus, CapacityReservationStatusDict
from .enums.interconnect_status import InterconnectStatusOrStr


class CapacityBlockStatus(SdkBaseModel):
    capacity_block_id: Optional[str] = Field(default=UNSET, alias="CapacityBlockId")
    """The ID of the Capacity Block."""

    interconnect_status: Optional[InterconnectStatusOrStr] = Field(default=UNSET, alias="InterconnectStatus")
    """The status of the high-bandwidth accelerator interconnect. Possible states include: ok the accelerator
    interconnect is healthy. impaired - accelerator interconnect communication is impaired. insufficient-data -
    insufficient data to determine accelerator interconnect status."""

    total_capacity: Optional[int] = Field(default=UNSET, alias="TotalCapacity")
    """The combined amount of Available and Unavailable capacity in the Capacity Block."""

    total_available_capacity: Optional[int] = Field(default=UNSET, alias="TotalAvailableCapacity")
    """The remaining capacity. Indicates the number of resources that can be launched into the Capacity Block."""

    total_unavailable_capacity: Optional[int] = Field(default=UNSET, alias="TotalUnavailableCapacity")
    """The unavailable capacity. Indicates the instance capacity that is unavailable for use due to a system status
    check failure."""

    capacity_reservation_statuses: Optional[list[CapacityReservationStatus]] = Field(
        default=UNSET, alias="CapacityReservationStatuses"
    )
    """The availability of capacity for the Capacity Block reservations."""


class CapacityBlockStatusDict(TypedDict):
    capacity_block_id: NotRequired[str]
    interconnect_status: NotRequired[InterconnectStatusOrStr]
    total_capacity: NotRequired[int]
    total_available_capacity: NotRequired[int]
    total_unavailable_capacity: NotRequired[int]
    capacity_reservation_statuses: NotRequired[list[CapacityReservationStatusDict]]
