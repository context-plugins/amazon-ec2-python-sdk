from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.interruption_type_interruption_info import InterruptionTypeInterruptionInfoOrStr


class InterruptionInfo(SdkBaseModel):
    source_capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="SourceCapacityReservationId")
    """The ID of the source Capacity Reservation from which the interruptible reservation was created."""

    interruption_type: Optional[InterruptionTypeInterruptionInfoOrStr] = Field(default=UNSET, alias="InterruptionType")
    """The interruption type that determines how instances are terminated when capacity is reclaimed."""


class InterruptionInfoDict(TypedDict):
    source_capacity_reservation_id: NotRequired[str]
    interruption_type: NotRequired[InterruptionTypeInterruptionInfoOrStr]
