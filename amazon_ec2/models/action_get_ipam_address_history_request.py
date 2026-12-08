from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActionGetIpamAddressHistoryRequest(SdkBaseModel):
    action: Literal["GetIpamAddressHistory"] = Field(default="GetIpamAddressHistory", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    cidr: str = Field(alias="Cidr")
    """The CIDR you want the history of. The CIDR can be an IPv4 or IPv6 IP address range. If you enter a /16 IPv4 CIDR,
    you will get records that match it exactly. You will not get records for any subnets within the /16 CIDR."""

    ipam_scope_id: str = Field(alias="IpamScopeId")
    """The ID of the IPAM scope that the CIDR is in."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC you want your history records filtered by."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The start of the time period for which you are looking for history. If you omit this option, it will default to
    the value of EndTime."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The end of the time period for which you are looking for history. If you omit this option, it will default to the
    current time."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of historical results you would like returned per page. Defaults to 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionGetIpamAddressHistoryRequestDict(TypedDict):
    action: Literal["GetIpamAddressHistory"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    cidr: str
    ipam_scope_id: str
    vpc_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
