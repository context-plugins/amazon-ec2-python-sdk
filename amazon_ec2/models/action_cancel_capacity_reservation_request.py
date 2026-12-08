from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.apply_cancellation_charges import ApplyCancellationChargesOrStr


class ActionCancelCapacityReservationRequest(SdkBaseModel):
    action: Literal["CancelCapacityReservation"] = Field(default="CancelCapacityReservation", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_id: str = Field(alias="CapacityReservationId")
    """The ID of the Capacity Reservation to be cancelled."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    apply_cancellation_charges: Optional[ApplyCancellationChargesOrStr] = Field(
        default=UNSET, alias="ApplyCancellationCharges"
    )
    """Specifies the cancellation charge type to apply when cancelling a future-dated Capacity Reservation during its
    commitment duration. Possible values include commitment-wind-down, which continues billing for the remaining
    commitment duration without delivering capacity."""

    quote_id: Optional[str] = Field(default=UNSET, alias="QuoteId")
    """The ID of the cancellation quote to use for the cancellation. You can generate a cancellation quote by using the
    CreateCapacityReservationCancellationQuote action. The cancellation quote must be in an active state."""


class ActionCancelCapacityReservationRequestDict(TypedDict):
    action: Literal["CancelCapacityReservation"]
    version: Literal["2016-11-15"]
    capacity_reservation_id: str
    dry_run: NotRequired[bool]
    apply_cancellation_charges: NotRequired[ApplyCancellationChargesOrStr]
    quote_id: NotRequired[str]
