from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cancel_capacity_reservation_fleet_error import (
    CancelCapacityReservationFleetError,
    CancelCapacityReservationFleetErrorDict,
)


class FailedCapacityReservationFleetCancellationResult(SdkBaseModel):
    capacity_reservation_fleet_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationFleetId")
    """The ID of the Capacity Reservation Fleet that could not be cancelled."""

    cancel_capacity_reservation_fleet_error: Optional[CancelCapacityReservationFleetError] = Field(
        default=UNSET, alias="CancelCapacityReservationFleetError"
    )


class FailedCapacityReservationFleetCancellationResultDict(TypedDict):
    capacity_reservation_fleet_id: NotRequired[str]
    cancel_capacity_reservation_fleet_error: NotRequired[CancelCapacityReservationFleetErrorDict]
