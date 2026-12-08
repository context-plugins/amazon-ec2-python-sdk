from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateLocalGatewayRouteTableVpcAssociationRequest(SdkBaseModel):
    action: Literal["CreateLocalGatewayRouteTableVpcAssociation"] = Field(
        default="CreateLocalGatewayRouteTableVpcAssociation", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    local_gateway_route_table_id: str = Field(alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the local gateway route table VPC association."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateLocalGatewayRouteTableVpcAssociationRequestDict(TypedDict):
    action: Literal["CreateLocalGatewayRouteTableVpcAssociation"]
    version: Literal["2016-11-15"]
    local_gateway_route_table_id: str
    vpc_id: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
