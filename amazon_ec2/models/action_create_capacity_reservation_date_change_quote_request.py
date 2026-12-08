from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateCapacityReservationDateChangeQuoteRequest(SdkBaseModel):
    action: Literal["CreateCapacityReservationDateChangeQuote"] = Field(
        default="CreateCapacityReservationDateChangeQuote", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_id: str = Field(alias="CapacityReservationId")
    """The ID of the Capacity Reservation."""

    new_start_date: RFC3339DateTime = Field(alias="NewStartDate")
    """The requested new start date for the Capacity Reservation, in the ISO8601 format in the UTC time zone
    (YYYY-MM-DDThh:mm:ss.sssZ). The new start date must be later than the current start date and within the cumulative
    30-day pushout limit."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensure Idempotency."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the date change quote."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateCapacityReservationDateChangeQuoteRequestDict(TypedDict):
    action: Literal["CreateCapacityReservationDateChangeQuote"]
    version: Literal["2016-11-15"]
    capacity_reservation_id: str
    new_start_date: RFC3339DateTime
    client_token: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
