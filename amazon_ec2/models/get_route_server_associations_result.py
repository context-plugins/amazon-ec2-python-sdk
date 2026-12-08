from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server_association import RouteServerAssociation, RouteServerAssociationDict


class GetRouteServerAssociationsResult(SdkBaseModel):
    route_server_associations: Optional[list[RouteServerAssociation]] = Field(
        default=UNSET, alias="RouteServerAssociations"
    )
    """Information about the associations for the specified route server."""


class GetRouteServerAssociationsResultDict(TypedDict):
    route_server_associations: NotRequired[list[RouteServerAssociationDict]]
