from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeCapacityReservationCancellationQuotesRequest(SdkBaseModel):
    action: Literal["DescribeCapacityReservationCancellationQuotes"] = Field(
        default="DescribeCapacityReservationCancellationQuotes", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_reservation_cancellation_quote_ids: Optional[list[str]] = Field(
        default=UNSET, alias="CapacityReservationCancellationQuoteIds"
    )
    """The IDs of the cancellation quotes to describe."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. Filter names and values are case-sensitive."""


class ActionDescribeCapacityReservationCancellationQuotesRequestDict(TypedDict):
    action: Literal["DescribeCapacityReservationCancellationQuotes"]
    version: Literal["2016-11-15"]
    capacity_reservation_cancellation_quote_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
