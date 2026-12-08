from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribePublicIpv4PoolsRequest(SdkBaseModel):
    action: Literal["DescribePublicIpv4Pools"] = Field(default="DescribePublicIpv4Pools", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    pool_ids: Optional[list[str]] = Field(default=UNSET, alias="PoolIds")
    """The IDs of the address pools."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. tag: - The key/value combination of a tag assigned to the resource. Use the tag key in the
    filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key
    Owner and the value TeamA, specify tag:Owner for the filter name and TeamA for the filter value. tag-key - The key
    of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key,
    regardless of the tag value."""


class ActionDescribePublicIpv4PoolsRequestDict(TypedDict):
    action: Literal["DescribePublicIpv4Pools"]
    version: Literal["2016-11-15"]
    pool_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
