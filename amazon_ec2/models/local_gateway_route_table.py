from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode import ModeOrStr
from .state_reason import StateReason, StateReasonDict
from .tag_model import TagModel, TagModelDict


class LocalGatewayRouteTable(SdkBaseModel):
    local_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""

    local_gateway_route_table_arn: Optional[str] = Field(default=UNSET, alias="LocalGatewayRouteTableArn")
    """The Amazon Resource Name (ARN) of the local gateway route table."""

    local_gateway_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayId")
    """The ID of the local gateway."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the local gateway route table."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state of the local gateway route table."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the local gateway route table."""

    mode: Optional[ModeOrStr] = Field(default=UNSET, alias="Mode")
    """The mode of the local gateway route table."""

    state_reason: Optional[StateReason] = Field(default=UNSET, alias="StateReason")


class LocalGatewayRouteTableDict(TypedDict):
    local_gateway_route_table_id: NotRequired[str]
    local_gateway_route_table_arn: NotRequired[str]
    local_gateway_id: NotRequired[str]
    outpost_arn: NotRequired[str]
    owner_id: NotRequired[str]
    state: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    mode: NotRequired[ModeOrStr]
    state_reason: NotRequired[StateReasonDict]
