from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_connect_api import (
    StateAmazonElasticComputeCloudTransitGatewayConnectApiOrStr,
)
from .tag_model import TagModel, TagModelDict
from .transit_gateway_connect_options import TransitGatewayConnectOptions, TransitGatewayConnectOptionsDict


class TransitGatewayConnect(SdkBaseModel):
    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the Connect attachment."""

    transport_transit_gateway_attachment_id: Optional[str] = Field(
        default=UNSET, alias="TransportTransitGatewayAttachmentId"
    )
    """The ID of the attachment from which the Connect attachment was created."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway."""

    state: Optional[StateAmazonElasticComputeCloudTransitGatewayConnectApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the attachment."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The creation time."""

    options: Optional[TransitGatewayConnectOptions] = Field(default=UNSET, alias="Options")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the attachment."""


class TransitGatewayConnectDict(TypedDict):
    transit_gateway_attachment_id: NotRequired[str]
    transport_transit_gateway_attachment_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayConnectApiOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    options: NotRequired[TransitGatewayConnectOptionsDict]
    tags: NotRequired[list[TagModelDict]]
