from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class VpnConcentrator(SdkBaseModel):
    vpn_concentrator_id: Optional[str] = Field(default=UNSET, alias="VpnConcentratorId")
    """The ID of the VPN concentrator."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The current state of the VPN concentrator."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway associated with the VPN concentrator."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway attachment for the VPN concentrator."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of VPN concentrator."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the VPN concentrator."""


class VpnConcentratorDict(TypedDict):
    vpn_concentrator_id: NotRequired[str]
    state: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    transit_gateway_attachment_id: NotRequired[str]
    type_: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
