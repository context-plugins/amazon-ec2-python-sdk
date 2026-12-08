from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .security_group_vpc_association import SecurityGroupVpcAssociation, SecurityGroupVpcAssociationDict


class DescribeSecurityGroupVpcAssociationsResult(SdkBaseModel):
    security_group_vpc_associations: Optional[list[SecurityGroupVpcAssociation]] = Field(
        default=UNSET, alias="SecurityGroupVpcAssociations"
    )
    """The security group VPC associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeSecurityGroupVpcAssociationsResultDict(TypedDict):
    security_group_vpc_associations: NotRequired[list[SecurityGroupVpcAssociationDict]]
    next_token: NotRequired[str]
