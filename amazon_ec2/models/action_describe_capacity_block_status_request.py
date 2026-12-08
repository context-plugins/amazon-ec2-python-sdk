from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeCapacityBlockStatusRequest(SdkBaseModel):
    action: Literal["DescribeCapacityBlockStatus"] = Field(default="DescribeCapacityBlockStatus", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_block_ids: Optional[list[str]] = Field(default=UNSET, alias="CapacityBlockIds")
    """The ID of the Capacity Block."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. interconnect-status - The status of the interconnect for the Capacity Block (ok | impaired |
    insufficient-data)."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeCapacityBlockStatusRequestDict(TypedDict):
    action: Literal["DescribeCapacityBlockStatus"]
    version: Literal["2016-11-15"]
    capacity_block_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
