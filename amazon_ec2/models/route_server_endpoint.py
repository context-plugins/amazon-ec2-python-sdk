from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_route_server_endpoint_api import (
    StateAmazonElasticComputeCloudRouteServerEndpointApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class RouteServerEndpoint(SdkBaseModel):
    route_server_id: Optional[str] = Field(default=UNSET, alias="RouteServerId")
    """The ID of the route server associated with this endpoint."""

    route_server_endpoint_id: Optional[str] = Field(default=UNSET, alias="RouteServerEndpointId")
    """The unique identifier of the route server endpoint."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC containing the endpoint."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet to place the route server endpoint into."""

    eni_id: Optional[str] = Field(default=UNSET, alias="EniId")
    """The ID of the Elastic network interface for the endpoint."""

    eni_address: Optional[str] = Field(default=UNSET, alias="EniAddress")
    """The IP address of the Elastic network interface for the endpoint."""

    state: Optional[StateAmazonElasticComputeCloudRouteServerEndpointApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of the route server endpoint."""

    failure_reason: Optional[str] = Field(default=UNSET, alias="FailureReason")
    """The reason for any failure in endpoint creation or operation."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the route server endpoint."""


class RouteServerEndpointDict(TypedDict):
    route_server_id: NotRequired[str]
    route_server_endpoint_id: NotRequired[str]
    vpc_id: NotRequired[str]
    subnet_id: NotRequired[str]
    eni_id: NotRequired[str]
    eni_address: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudRouteServerEndpointApiOrStr]
    failure_reason: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
