from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .propagating_vgw import PropagatingVgw, PropagatingVgwDict
from .route import Route, RouteDict
from .route_table_association import RouteTableAssociation, RouteTableAssociationDict
from .tag_model import TagModel, TagModelDict


class RouteTable(SdkBaseModel):
    associations: Optional[list[RouteTableAssociation]] = Field(default=UNSET, alias="Associations")
    """The associations between the route table and your subnets or gateways."""

    propagating_vgws: Optional[list[PropagatingVgw]] = Field(default=UNSET, alias="PropagatingVgws")
    """Any virtual private gateway (VGW) propagating routes."""

    route_table_id: Optional[str] = Field(default=UNSET, alias="RouteTableId")
    """The ID of the route table."""

    routes: Optional[list[Route]] = Field(default=UNSET, alias="Routes")
    """The routes in the route table."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the route table."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the route table."""


class RouteTableDict(TypedDict):
    associations: NotRequired[list[RouteTableAssociationDict]]
    propagating_vgws: NotRequired[list[PropagatingVgwDict]]
    route_table_id: NotRequired[str]
    routes: NotRequired[list[RouteDict]]
    tags: NotRequired[list[TagModelDict]]
    vpc_id: NotRequired[str]
    owner_id: NotRequired[str]
