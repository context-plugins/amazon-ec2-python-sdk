from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeCapacityBlocksRequest(SdkBaseModel):
    action: Literal["DescribeCapacityBlocks"] = Field(default="DescribeCapacityBlocks", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_block_ids: Optional[list[str]] = Field(default=UNSET, alias="CapacityBlockIds")
    """The IDs of the Capacity Blocks."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. capacity-block-id - The ID of the Capacity Block. ultraserver-type - The Capacity Block
    type. The type can be instances or ultraservers. availability-zone - The Availability Zone of the Capacity Block.
    start-date - The date and time at which the Capacity Block was started. end-date - The date and time at which the
    Capacity Block expires. When a Capacity Block expires, all instances in the Capacity Block are terminated.
    create-date - The date and time at which the Capacity Block was created. state - The state of the Capacity Block
    (active | expired | unavailable | cancelled"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeCapacityBlocksRequestDict(TypedDict):
    action: Literal["DescribeCapacityBlocks"]
    version: Literal["2016-11-15"]
    capacity_block_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
