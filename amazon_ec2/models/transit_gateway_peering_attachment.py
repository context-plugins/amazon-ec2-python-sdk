from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_peering_attachment_api import (
    StateAmazonElasticComputeCloudTransitGatewayPeeringAttachmentApiOrStr,
)
from .peering_attachment_status import PeeringAttachmentStatus, PeeringAttachmentStatusDict
from .peering_tgw_info import PeeringTgwInfo, PeeringTgwInfoDict
from .tag_model import TagModel, TagModelDict
from .transit_gateway_peering_attachment_options import (
    TransitGatewayPeeringAttachmentOptions,
    TransitGatewayPeeringAttachmentOptionsDict,
)


class TransitGatewayPeeringAttachment(SdkBaseModel):
    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the transit gateway peering attachment."""

    accepter_transit_gateway_attachment_id: Optional[str] = Field(
        default=UNSET, alias="AccepterTransitGatewayAttachmentId"
    )
    """The ID of the accepter transit gateway attachment."""

    requester_tgw_info: Optional[PeeringTgwInfo] = Field(default=UNSET, alias="RequesterTgwInfo")
    accepter_tgw_info: Optional[PeeringTgwInfo] = Field(default=UNSET, alias="AccepterTgwInfo")
    options: Optional[TransitGatewayPeeringAttachmentOptions] = Field(default=UNSET, alias="Options")
    status: Optional[PeeringAttachmentStatus] = Field(default=UNSET, alias="Status")
    state: Optional[StateAmazonElasticComputeCloudTransitGatewayPeeringAttachmentApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the transit gateway peering attachment. Note that the initiating state has been deprecated."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The time the transit gateway peering attachment was created."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the transit gateway peering attachment."""


class TransitGatewayPeeringAttachmentDict(TypedDict):
    transit_gateway_attachment_id: NotRequired[str]
    accepter_transit_gateway_attachment_id: NotRequired[str]
    requester_tgw_info: NotRequired[PeeringTgwInfoDict]
    accepter_tgw_info: NotRequired[PeeringTgwInfoDict]
    options: NotRequired[TransitGatewayPeeringAttachmentOptionsDict]
    status: NotRequired[PeeringAttachmentStatusDict]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayPeeringAttachmentApiOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
