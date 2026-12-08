from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionGetSecurityGroupsForVpcRequest(SdkBaseModel):
    action: Literal["GetSecurityGroupsForVpc"] = Field(default="GetSecurityGroupsForVpc", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpc_id: str = Field(alias="VpcId")
    """The VPC ID where the security group can be used."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. If using multiple filters, the results include security groups which match all filters. group-id:
    The security group ID. description: The security group's description. group-name: The security group name. owner-id:
    The security group owner ID. primary-vpc-id: The VPC ID in which the security group was created."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetSecurityGroupsForVpcRequestDict(TypedDict):
    action: Literal["GetSecurityGroupsForVpc"]
    version: Literal["2016-11-15"]
    vpc_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
