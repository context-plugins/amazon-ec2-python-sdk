from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeClientVpnAuthorizationRulesRequest(SdkBaseModel):
    action: Literal["DescribeClientVpnAuthorizationRules"] = Field(
        default="DescribeClientVpnAuthorizationRules", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next page of results."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. Filter names and values are case-sensitive. description - The description of the
    authorization rule. destination-cidr - The CIDR of the network to which the authorization rule applies. group-id -
    The ID of the Active Directory group to which the authorization rule grants access."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results can be seen by
    sending another request with the nextToken value."""


class ActionDescribeClientVpnAuthorizationRulesRequestDict(TypedDict):
    action: Literal["DescribeClientVpnAuthorizationRules"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    dry_run: NotRequired[bool]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
