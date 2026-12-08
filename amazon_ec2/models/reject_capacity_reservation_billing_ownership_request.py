from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RejectCapacityReservationBillingOwnershipRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    capacity_reservation_id: str = Field(alias="CapacityReservationId")
    """The ID of the Capacity Reservation for which to reject the request."""


class RejectCapacityReservationBillingOwnershipRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    capacity_reservation_id: str
