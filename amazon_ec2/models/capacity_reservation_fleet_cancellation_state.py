from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.current_fleet_state import CurrentFleetStateOrStr
from .enums.previous_fleet_state import PreviousFleetStateOrStr


class CapacityReservationFleetCancellationState(SdkBaseModel):
    current_fleet_state: Optional[CurrentFleetStateOrStr] = Field(default=UNSET, alias="CurrentFleetState")
    """The current state of the Capacity Reservation Fleet."""

    previous_fleet_state: Optional[PreviousFleetStateOrStr] = Field(default=UNSET, alias="PreviousFleetState")
    """The previous state of the Capacity Reservation Fleet."""

    capacity_reservation_fleet_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationFleetId")
    """The ID of the Capacity Reservation Fleet that was successfully cancelled."""


class CapacityReservationFleetCancellationStateDict(TypedDict):
    current_fleet_state: NotRequired[CurrentFleetStateOrStr]
    previous_fleet_state: NotRequired[PreviousFleetStateOrStr]
    capacity_reservation_fleet_id: NotRequired[str]
