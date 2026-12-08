from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_route_server_peer_api import (
    StateAmazonElasticComputeCloudRouteServerPeerApiOrStr,
)
from .route_server_bfd_status import RouteServerBfdStatus, RouteServerBfdStatusDict
from .route_server_bgp_options import RouteServerBgpOptions, RouteServerBgpOptionsDict
from .route_server_bgp_status import RouteServerBgpStatus, RouteServerBgpStatusDict
from .tag_model import TagModel, TagModelDict


class RouteServerPeer(SdkBaseModel):
    route_server_peer_id: Optional[str] = Field(default=UNSET, alias="RouteServerPeerId")
    """The unique identifier of the route server peer."""

    route_server_endpoint_id: Optional[str] = Field(default=UNSET, alias="RouteServerEndpointId")
    """The ID of the route server endpoint associated with this peer."""

    route_server_id: Optional[str] = Field(default=UNSET, alias="RouteServerId")
    """The ID of the route server associated with this peer."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC containing the route server peer."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet containing the route server peer."""

    state: Optional[StateAmazonElasticComputeCloudRouteServerPeerApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of the route server peer."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """The reason for any failure in peer creation or operation."""

    endpoint_eni_id: Optional[str] = Field(default=UNSET, alias="EndpointEniId")
    """The ID of the Elastic network interface for the route server endpoint."""

    endpoint_eni_address: Optional[str] = Field(default=UNSET, alias="EndpointEniAddress")
    """The IP address of the Elastic network interface for the route server endpoint."""

    peer_address: Optional[str] = Field(default=UNSET, alias="PeerAddress")
    """The IPv4 address of the peer device."""

    bgp_options: Optional[RouteServerBgpOptions] = Field(default=UNSET, alias="BgpOptions")
    bgp_status: Optional[RouteServerBgpStatus] = Field(default=UNSET, alias="BgpStatus")
    bfd_status: Optional[RouteServerBfdStatus] = Field(default=UNSET, alias="BfdStatus")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the route server peer."""


class RouteServerPeerDict(TypedDict):
    route_server_peer_id: NotRequired[str]
    route_server_endpoint_id: NotRequired[str]
    route_server_id: NotRequired[str]
    vpc_id: NotRequired[str]
    subnet_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudRouteServerPeerApiOrStr]
    failure_reason: NotRequired[str]
    endpoint_eni_id: NotRequired[str]
    endpoint_eni_address: NotRequired[str]
    peer_address: NotRequired[str]
    bgp_options: NotRequired[RouteServerBgpOptionsDict]
    bgp_status: NotRequired[RouteServerBgpStatusDict]
    bfd_status: NotRequired[RouteServerBfdStatusDict]
    tags: NotRequired[list[TagModelDict]]
