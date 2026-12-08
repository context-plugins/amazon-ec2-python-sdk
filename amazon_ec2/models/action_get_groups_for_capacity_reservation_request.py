from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetGroupsForCapacityReservationRequest(SdkBaseModel):
    action: Literal["GetGroupsForCapacityReservation"] = Field(
        default="GetGroupsForCapacityReservation", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_id: str = Field(alias="CapacityReservationId")
    """The ID of the Capacity Reservation. If you specify a Capacity Reservation that is shared with you, the operation
    returns only Capacity Reservation groups that you own."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetGroupsForCapacityReservationRequestDict(TypedDict):
    action: Literal["GetGroupsForCapacityReservation"]
    version: Literal["2016-11-15"]
    capacity_reservation_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
