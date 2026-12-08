from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_route_server_association import StateRouteServerAssociationOrStr


class RouteServerAssociation(SdkBaseModel):
    route_server_id: Optional[str] = Field(default=UNSET, alias="RouteServerId")
    """The ID of the associated route server."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the associated VPC."""

    state: Optional[StateRouteServerAssociationOrStr] = Field(default=UNSET, alias="State")
    """The current state of the association."""


class RouteServerAssociationDict(TypedDict):
    route_server_id: NotRequired[str]
    vpc_id: NotRequired[str]
    state: NotRequired[StateRouteServerAssociationOrStr]
