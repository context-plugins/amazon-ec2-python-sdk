from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coip_pool import CoipPool, CoipPoolDict


class DescribeCoipPoolsResult(SdkBaseModel):
    coip_pools: Optional[list[CoipPool]] = Field(default=UNSET, alias="CoipPools")
    """Information about the address pools."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeCoipPoolsResultDict(TypedDict):
    coip_pools: NotRequired[list[CoipPoolDict]]
    next_token: NotRequired[str]
