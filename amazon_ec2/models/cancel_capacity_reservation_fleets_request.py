from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelCapacityReservationFleetsRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    capacity_reservation_fleet_ids: list[str] = Field(alias="CapacityReservationFleetIds")
    """The IDs of the Capacity Reservation Fleets to cancel."""


class CancelCapacityReservationFleetsRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    capacity_reservation_fleet_ids: list[str]
