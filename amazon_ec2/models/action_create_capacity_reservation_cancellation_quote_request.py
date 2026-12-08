from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateCapacityReservationCancellationQuoteRequest(SdkBaseModel):
    action: Literal["CreateCapacityReservationCancellationQuote"] = Field(
        default="CreateCapacityReservationCancellationQuote", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_id: str = Field(alias="CapacityReservationId")
    """The ID of the Capacity Reservation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensure Idempotency."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the cancellation quote."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateCapacityReservationCancellationQuoteRequestDict(TypedDict):
    action: Literal["CreateCapacityReservationCancellationQuote"]
    version: Literal["2016-11-15"]
    capacity_reservation_id: str
    client_token: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
