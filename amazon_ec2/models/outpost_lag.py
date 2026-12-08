from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class OutpostLag(SdkBaseModel):
    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Number (ARN) of the Outpost LAG."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Outpost LAG owner."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The current state of the Outpost LAG."""

    outpost_lag_id: Optional[str] = Field(default=UNSET, alias="OutpostLagId")
    """The ID of the Outpost LAG."""

    local_gateway_virtual_interface_ids: Optional[list[str]] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterfaceIds"
    )
    """The IDs of the local gateway virtual interfaces associated with the Outpost LAG."""

    service_link_virtual_interface_ids: Optional[list[str]] = Field(
        default=UNSET, alias="ServiceLinkVirtualInterfaceIds"
    )
    """The service link virtual interface IDs associated with the Outpost LAG."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags associated with the Outpost LAG."""


class OutpostLagDict(TypedDict):
    outpost_arn: NotRequired[str]
    owner_id: NotRequired[str]
    state: NotRequired[str]
    outpost_lag_id: NotRequired[str]
    local_gateway_virtual_interface_ids: NotRequired[list[str]]
    service_link_virtual_interface_ids: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
