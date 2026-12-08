from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_fleet_cancellation_state import (
    CapacityReservationFleetCancellationState,
    CapacityReservationFleetCancellationStateDict,
)
from .failed_capacity_reservation_fleet_cancellation_result import (
    FailedCapacityReservationFleetCancellationResult,
    FailedCapacityReservationFleetCancellationResultDict,
)


class CancelCapacityReservationFleetsResult(SdkBaseModel):
    successful_fleet_cancellations: Optional[list[CapacityReservationFleetCancellationState]] = Field(
        default=UNSET, alias="SuccessfulFleetCancellations"
    )
    """Information about the Capacity Reservation Fleets that were successfully cancelled."""

    failed_fleet_cancellations: Optional[list[FailedCapacityReservationFleetCancellationResult]] = Field(
        default=UNSET, alias="FailedFleetCancellations"
    )
    """Information about the Capacity Reservation Fleets that could not be cancelled."""


class CancelCapacityReservationFleetsResultDict(TypedDict):
    successful_fleet_cancellations: NotRequired[list[CapacityReservationFleetCancellationStateDict]]
    failed_fleet_cancellations: NotRequired[list[FailedCapacityReservationFleetCancellationResultDict]]
