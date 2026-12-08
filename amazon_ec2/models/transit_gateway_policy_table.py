from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_transit_gateway_policy_table import StateTransitGatewayPolicyTableOrStr
from .tag_model import TagModel, TagModelDict


class TransitGatewayPolicyTable(SdkBaseModel):
    transit_gateway_policy_table_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayPolicyTableId")
    """The ID of the transit gateway policy table."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway."""

    state: Optional[StateTransitGatewayPolicyTableOrStr] = Field(default=UNSET, alias="State")
    """The state of the transit gateway policy table"""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The timestamp when the transit gateway policy table was created."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """he key-value pairs associated with the transit gateway policy table."""


class TransitGatewayPolicyTableDict(TypedDict):
    transit_gateway_policy_table_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    state: NotRequired[StateTransitGatewayPolicyTableOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
