from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeAddressTransfersRequest(SdkBaseModel):
    action: Literal["DescribeAddressTransfers"] = Field(default="DescribeAddressTransfers", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    allocation_ids: Optional[list[str]] = Field(default=UNSET, alias="AllocationIds")
    """The allocation IDs of Elastic IP addresses."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of address transfers to return in one page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeAddressTransfersRequestDict(TypedDict):
    action: Literal["DescribeAddressTransfers"]
    version: Literal["2016-11-15"]
    allocation_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
