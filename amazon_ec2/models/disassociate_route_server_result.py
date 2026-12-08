from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server_association import RouteServerAssociation, RouteServerAssociationDict


class DisassociateRouteServerResult(SdkBaseModel):
    route_server_association: Optional[RouteServerAssociation] = Field(default=UNSET, alias="RouteServerAssociation")


class DisassociateRouteServerResultDict(TypedDict):
    route_server_association: NotRequired[RouteServerAssociationDict]
