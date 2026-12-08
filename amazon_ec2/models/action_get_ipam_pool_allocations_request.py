from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionGetIpamPoolAllocationsRequest(SdkBaseModel):
    action: Literal["GetIpamPoolAllocations"] = Field(default="GetIpamPoolAllocations", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_pool_id: str = Field(alias="IpamPoolId")
    """The ID of the IPAM pool you want to see the allocations for."""

    ipam_pool_allocation_id: Optional[str] = Field(default=UNSET, alias="IpamPoolAllocationId")
    """The ID of the allocation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters for the request. For more information about filtering, see Filtering CLI output."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results you would like returned per page."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionGetIpamPoolAllocationsRequestDict(TypedDict):
    action: Literal["GetIpamPoolAllocations"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_pool_id: str
    ipam_pool_allocation_id: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
