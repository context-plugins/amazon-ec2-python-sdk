from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_transit_gateway_route_table import StateTransitGatewayRouteTableOrStr
from .tag_model import TagModel, TagModelDict


class TransitGatewayRouteTable(SdkBaseModel):
    transit_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayRouteTableId")
    """The ID of the transit gateway route table."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway."""

    state: Optional[StateTransitGatewayRouteTableOrStr] = Field(default=UNSET, alias="State")
    """The state of the transit gateway route table."""

    default_association_route_table: Optional[bool] = Field(default=UNSET, alias="DefaultAssociationRouteTable")
    """Indicates whether this is the default association route table for the transit gateway."""

    default_propagation_route_table: Optional[bool] = Field(default=UNSET, alias="DefaultPropagationRouteTable")
    """Indicates whether this is the default propagation route table for the transit gateway."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The creation time."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the route table."""


class TransitGatewayRouteTableDict(TypedDict):
    transit_gateway_route_table_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    state: NotRequired[StateTransitGatewayRouteTableOrStr]
    default_association_route_table: NotRequired[bool]
    default_propagation_route_table: NotRequired[bool]
    creation_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
