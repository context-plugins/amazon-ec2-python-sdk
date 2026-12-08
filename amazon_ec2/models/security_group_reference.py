from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityGroupReference(SdkBaseModel):
    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of your security group."""

    referencing_vpc_id: Optional[str] = Field(default=UNSET, alias="ReferencingVpcId")
    """The ID of the VPC with the referencing security group."""

    vpc_peering_connection_id: Optional[str] = Field(default=UNSET, alias="VpcPeeringConnectionId")
    """The ID of the VPC peering connection (if applicable). For more information about security group referencing for
    peering connections, see Update your security groups to reference peer security groups in the VPC Peering Guide."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway (if applicable)."""


class SecurityGroupReferenceDict(TypedDict):
    group_id: NotRequired[str]
    referencing_vpc_id: NotRequired[str]
    vpc_peering_connection_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
