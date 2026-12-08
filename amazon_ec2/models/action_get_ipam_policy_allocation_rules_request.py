from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_alb import ResourceTypeAlbOrStr
from .filter import Filter, FilterDict


class ActionGetIpamPolicyAllocationRulesRequest(SdkBaseModel):
    action: Literal["GetIpamPolicyAllocationRules"] = Field(default="GetIpamPolicyAllocationRules", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_policy_id: str = Field(alias="IpamPolicyId")
    """The ID of the IPAM policy for which to get allocation rules."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters for the allocation rules."""

    locale: Optional[str] = Field(default=UNSET, alias="Locale")
    """The locale for which to get the allocation rules."""

    resource_type: Optional[ResourceTypeAlbOrStr] = Field(default=UNSET, alias="ResourceType")
    """The resource type for which to get the allocation rules. The Amazon Web Services service or resource type that
    can use IP addresses through IPAM policies. Supported services and resource types include: Elastic IP addresses"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionGetIpamPolicyAllocationRulesRequestDict(TypedDict):
    action: Literal["GetIpamPolicyAllocationRules"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_policy_id: str
    filters: NotRequired[list[FilterDict]]
    locale: NotRequired[str]
    resource_type: NotRequired[ResourceTypeAlbOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
