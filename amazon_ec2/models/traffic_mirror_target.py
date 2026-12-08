from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_elastic_compute_cloud_traffic_mirror_target_api import (
    TypeAmazonElasticComputeCloudTrafficMirrorTargetApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class TrafficMirrorTarget(SdkBaseModel):
    traffic_mirror_target_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorTargetId")
    """The ID of the Traffic Mirror target."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The network interface ID that is attached to the target."""

    network_load_balancer_arn: Optional[str] = Field(default=UNSET, alias="NetworkLoadBalancerArn")
    """The Amazon Resource Name (ARN) of the Network Load Balancer."""

    type_: Optional[TypeAmazonElasticComputeCloudTrafficMirrorTargetApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of Traffic Mirror target."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """Information about the Traffic Mirror target."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the account that owns the Traffic Mirror target."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the Traffic Mirror target."""

    gateway_load_balancer_endpoint_id: Optional[str] = Field(default=UNSET, alias="GatewayLoadBalancerEndpointId")
    """The ID of the Gateway Load Balancer endpoint."""


class TrafficMirrorTargetDict(TypedDict):
    traffic_mirror_target_id: NotRequired[str]
    network_interface_id: NotRequired[str]
    network_load_balancer_arn: NotRequired[str]
    type_: NotRequired[TypeAmazonElasticComputeCloudTrafficMirrorTargetApiOrStr]
    description: NotRequired[str]
    owner_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    gateway_load_balancer_endpoint_id: NotRequired[str]
