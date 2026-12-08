from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityReservationConfiguration(SdkBaseModel):
    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of instances in the Capacity Reservation."""

    reservation_state: Optional[str] = Field(default=UNSET, alias="ReservationState")
    """The current state of the Capacity Reservation."""


class CapacityReservationConfigurationDict(TypedDict):
    instance_count: NotRequired[int]
    reservation_state: NotRequired[str]
