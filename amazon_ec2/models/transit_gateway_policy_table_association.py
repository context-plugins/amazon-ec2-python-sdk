from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_transit_gateway_policy_table_association import (
    ResourceTypeTransitGatewayPolicyTableAssociationOrStr,
)
from .enums.state_transit_gateway_policy_table_association import StateTransitGatewayPolicyTableAssociationOrStr


class TransitGatewayPolicyTableAssociation(SdkBaseModel):
    transit_gateway_policy_table_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayPolicyTableId")
    """The ID of the transit gateway policy table."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway attachment."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The resource ID of the transit gateway attachment."""

    resource_type: Optional[ResourceTypeTransitGatewayPolicyTableAssociationOrStr] = Field(
        default=UNSET, alias="ResourceType"
    )
    """The resource type for the transit gateway policy table association."""

    state: Optional[StateTransitGatewayPolicyTableAssociationOrStr] = Field(default=UNSET, alias="State")
    """The state of the transit gateway policy table association."""


class TransitGatewayPolicyTableAssociationDict(TypedDict):
    transit_gateway_policy_table_id: NotRequired[str]
    transit_gateway_attachment_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeTransitGatewayPolicyTableAssociationOrStr]
    state: NotRequired[StateTransitGatewayPolicyTableAssociationOrStr]
