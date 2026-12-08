from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server_association import RouteServerAssociation, RouteServerAssociationDict


class AssociateRouteServerResult(SdkBaseModel):
    route_server_association: Optional[RouteServerAssociation] = Field(default=UNSET, alias="RouteServerAssociation")


class AssociateRouteServerResultDict(TypedDict):
    route_server_association: NotRequired[RouteServerAssociationDict]
