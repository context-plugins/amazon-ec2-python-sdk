from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_route_table_association_state import StateRouteTableAssociationStateOrStr


class RouteTableAssociationState(SdkBaseModel):
    state: Optional[StateRouteTableAssociationStateOrStr] = Field(default=UNSET, alias="State")
    """The state of the association."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message, if applicable."""


class RouteTableAssociationStateDict(TypedDict):
    state: NotRequired[StateRouteTableAssociationStateOrStr]
    status_message: NotRequired[str]
