from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_connect_peer_api import (
    StateAmazonElasticComputeCloudTransitGatewayConnectPeerApiOrStr,
)
from .tag_model import TagModel, TagModelDict
from .transit_gateway_connect_peer_configuration import (
    TransitGatewayConnectPeerConfiguration,
    TransitGatewayConnectPeerConfigurationDict,
)


class TransitGatewayConnectPeer(SdkBaseModel):
    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the Connect attachment."""

    transit_gateway_connect_peer_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayConnectPeerId")
    """The ID of the Connect peer."""

    state: Optional[StateAmazonElasticComputeCloudTransitGatewayConnectPeerApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the Connect peer."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The creation time."""

    connect_peer_configuration: Optional[TransitGatewayConnectPeerConfiguration] = Field(
        default=UNSET, alias="ConnectPeerConfiguration"
    )
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the Connect peer."""


class TransitGatewayConnectPeerDict(TypedDict):
    transit_gateway_attachment_id: NotRequired[str]
    transit_gateway_connect_peer_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayConnectPeerApiOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    connect_peer_configuration: NotRequired[TransitGatewayConnectPeerConfigurationDict]
    tags: NotRequired[list[TagModelDict]]
