from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionGetIpamPolicyOrganizationTargetsRequest(SdkBaseModel):
    action: Literal["GetIpamPolicyOrganizationTargets"] = Field(
        default="GetIpamPolicyOrganizationTargets", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    ipam_policy_id: str = Field(alias="IpamPolicyId")
    """The ID of the IPAM policy for which to get Amazon Web Services Organizations targets."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters for the Amazon Web Services Organizations targets."""


class ActionGetIpamPolicyOrganizationTargetsRequestDict(TypedDict):
    action: Literal["GetIpamPolicyOrganizationTargets"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    ipam_policy_id: str
    filters: NotRequired[list[FilterDict]]
