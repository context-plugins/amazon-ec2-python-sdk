from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_table_association_state import RouteTableAssociationState, RouteTableAssociationStateDict


class ReplaceRouteTableAssociationResult(SdkBaseModel):
    new_association_id: Optional[str] = Field(default=UNSET, alias="NewAssociationId")
    """The ID of the new association."""

    association_state: Optional[RouteTableAssociationState] = Field(default=UNSET, alias="AssociationState")


class ReplaceRouteTableAssociationResultDict(TypedDict):
    new_association_id: NotRequired[str]
    association_state: NotRequired[RouteTableAssociationStateDict]
