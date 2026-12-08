from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_table_association_state import RouteTableAssociationState, RouteTableAssociationStateDict


class RouteTableAssociation(SdkBaseModel):
    main: Optional[bool] = Field(default=UNSET, alias="Main")
    """Indicates whether this is the main route table."""

    route_table_association_id: Optional[str] = Field(default=UNSET, alias="RouteTableAssociationId")
    """The ID of the association."""

    route_table_id: Optional[str] = Field(default=UNSET, alias="RouteTableId")
    """The ID of the route table."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet. A subnet ID is not returned for an implicit association."""

    gateway_id: Optional[str] = Field(default=UNSET, alias="GatewayId")
    """The ID of the internet gateway or virtual private gateway."""

    public_ipv4_pool: Optional[str] = Field(default=UNSET, alias="PublicIpv4Pool")
    """The ID of a public IPv4 pool. A public IPv4 pool is a pool of IPv4 addresses that you've brought to Amazon Web
    Services with BYOIP."""

    association_state: Optional[RouteTableAssociationState] = Field(default=UNSET, alias="AssociationState")


class RouteTableAssociationDict(TypedDict):
    main: NotRequired[bool]
    route_table_association_id: NotRequired[str]
    route_table_id: NotRequired[str]
    subnet_id: NotRequired[str]
    gateway_id: NotRequired[str]
    public_ipv4_pool: NotRequired[str]
    association_state: NotRequired[RouteTableAssociationStateDict]
