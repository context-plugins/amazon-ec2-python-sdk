from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeIpamPoliciesRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters for the IPAM policy description."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    ipam_policy_ids: Optional[list[str]] = Field(default=UNSET, alias="IpamPolicyIds")
    """The IDs of the IPAM policies to describe."""


class DescribeIpamPoliciesRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    ipam_policy_ids: NotRequired[list[str]]
