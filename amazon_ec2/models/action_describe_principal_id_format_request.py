from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribePrincipalIdFormatRequest(SdkBaseModel):
    action: Literal["DescribePrincipalIdFormat"] = Field(default="DescribePrincipalIdFormat", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    resources: Optional[list[str]] = Field(default=UNSET, alias="Resources")
    """The type of resource: bundle | conversion-task | customer-gateway | dhcp-options | elastic-ip-allocation |
    elastic-ip-association | export-task | flow-log | image | import-task | instance | internet-gateway | network-acl |
    network-acl-association | network-interface | network-interface-attachment | prefix-list | reservation | route-table
    | route-table-association | security-group | snapshot | subnet | subnet-cidr-block-association | volume | vpc |
    vpc-cidr-block-association | vpc-endpoint | vpc-peering-connection | vpn-connection | vpn-gateway"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. To retrieve the remaining results, make another call
    with the returned NextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to request the next page of results."""


class ActionDescribePrincipalIdFormatRequestDict(TypedDict):
    action: Literal["DescribePrincipalIdFormat"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    resources: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
