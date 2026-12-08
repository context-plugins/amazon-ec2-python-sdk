from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class LocalGatewayRouteTableVpcAssociation(SdkBaseModel):
    local_gateway_route_table_vpc_association_id: Optional[str] = Field(
        default=UNSET, alias="LocalGatewayRouteTableVpcAssociationId"
    )
    """The ID of the association."""

    local_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""

    local_gateway_route_table_arn: Optional[str] = Field(default=UNSET, alias="LocalGatewayRouteTableArn")
    """The Amazon Resource Name (ARN) of the local gateway route table for the association."""

    local_gateway_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayId")
    """The ID of the local gateway."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the local gateway route table for the association."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state of the association."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the association."""


class LocalGatewayRouteTableVpcAssociationDict(TypedDict):
    local_gateway_route_table_vpc_association_id: NotRequired[str]
    local_gateway_route_table_id: NotRequired[str]
    local_gateway_route_table_arn: NotRequired[str]
    local_gateway_id: NotRequired[str]
    vpc_id: NotRequired[str]
    owner_id: NotRequired[str]
    state: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
