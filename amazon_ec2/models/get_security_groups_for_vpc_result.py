from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_group_for_vpc import SecurityGroupForVpc, SecurityGroupForVpcDict


class GetSecurityGroupsForVpcResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    security_group_for_vpcs: Optional[list[SecurityGroupForVpc]] = Field(default=UNSET, alias="SecurityGroupForVpcs")
    """The security group that can be used by interfaces in the VPC."""


class GetSecurityGroupsForVpcResultDict(TypedDict):
    next_token: NotRequired[str]
    security_group_for_vpcs: NotRequired[list[SecurityGroupForVpcDict]]
