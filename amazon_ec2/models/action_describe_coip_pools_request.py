from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeCoipPoolsRequest(SdkBaseModel):
    action: Literal["DescribeCoipPools"] = Field(default="DescribeCoipPools", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    pool_ids: Optional[list[str]] = Field(default=UNSET, alias="PoolIds")
    """The IDs of the address pools."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. coip-pool.local-gateway-route-table-id - The ID of the local gateway route table.
    coip-pool.pool-id - The ID of the address pool."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeCoipPoolsRequestDict(TypedDict):
    action: Literal["DescribeCoipPools"]
    version: Literal["2016-11-15"]
    pool_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
