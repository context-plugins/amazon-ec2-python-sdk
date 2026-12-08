from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_eip import ResourceTypeEipOrStr
from .filter import Filter, FilterDict
from .request_ipam_resource_tag import RequestIpamResourceTag, RequestIpamResourceTagDict


class ActionGetIpamResourceCidrsRequest(SdkBaseModel):
    action: Literal["GetIpamResourceCidrs"] = Field(default="GetIpamResourceCidrs", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters for the request. For more information about filtering, see Filtering CLI output."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    ipam_scope_id: str = Field(alias="IpamScopeId")
    """The ID of the scope that the resource is in."""

    ipam_pool_id: Optional[str] = Field(default=UNSET, alias="IpamPoolId")
    """The ID of the IPAM pool that the resource is in."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_type: Optional[ResourceTypeEipOrStr] = Field(default=UNSET, alias="ResourceType")
    """The resource type."""

    resource_tag: Optional[RequestIpamResourceTag] = Field(default=UNSET, alias="ResourceTag")
    resource_owner: Optional[str] = Field(default=UNSET, alias="ResourceOwner")
    """The ID of the Amazon Web Services account that owns the resource."""


class ActionGetIpamResourceCidrsRequestDict(TypedDict):
    action: Literal["GetIpamResourceCidrs"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    ipam_scope_id: str
    ipam_pool_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeEipOrStr]
    resource_tag: NotRequired[RequestIpamResourceTagDict]
    resource_owner: NotRequired[str]
