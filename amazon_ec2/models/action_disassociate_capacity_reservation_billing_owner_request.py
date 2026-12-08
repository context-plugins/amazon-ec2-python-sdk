from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisassociateCapacityReservationBillingOwnerRequest(SdkBaseModel):
    action: Literal["DisassociateCapacityReservationBillingOwner"] = Field(
        default="DisassociateCapacityReservationBillingOwner", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    capacity_reservation_id: str = Field(alias="CapacityReservationId")
    """The ID of the Capacity Reservation."""

    unused_reservation_billing_owner_id: str = Field(alias="UnusedReservationBillingOwnerId")
    """The ID of the consumer account to which the request was sent."""


class ActionDisassociateCapacityReservationBillingOwnerRequestDict(TypedDict):
    action: Literal["DisassociateCapacityReservationBillingOwner"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    capacity_reservation_id: str
    unused_reservation_billing_owner_id: str
