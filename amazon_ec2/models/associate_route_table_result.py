from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_table_association_state import RouteTableAssociationState, RouteTableAssociationStateDict


class AssociateRouteTableResult(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The route table association ID. This ID is required for disassociating the route table."""

    association_state: Optional[RouteTableAssociationState] = Field(default=UNSET, alias="AssociationState")


class AssociateRouteTableResultDict(TypedDict):
    association_id: NotRequired[str]
    association_state: NotRequired[RouteTableAssociationStateDict]
