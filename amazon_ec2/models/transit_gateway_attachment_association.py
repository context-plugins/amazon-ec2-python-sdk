from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_associating import StateAssociatingOrStr


class TransitGatewayAttachmentAssociation(SdkBaseModel):
    transit_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayRouteTableId")
    """The ID of the route table for the transit gateway."""

    transit_gateway_policy_table_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayPolicyTableId")
    """The ID of the transit gateway policy table associated with the attachment."""

    state: Optional[StateAssociatingOrStr] = Field(default=UNSET, alias="State")
    """The state of the association."""


class TransitGatewayAttachmentAssociationDict(TypedDict):
    transit_gateway_route_table_id: NotRequired[str]
    transit_gateway_policy_table_id: NotRequired[str]
    state: NotRequired[StateAssociatingOrStr]
