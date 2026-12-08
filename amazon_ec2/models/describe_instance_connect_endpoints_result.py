from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_instance_connect_endpoint import Ec2InstanceConnectEndpoint, Ec2InstanceConnectEndpointDict


class DescribeInstanceConnectEndpointsResult(SdkBaseModel):
    instance_connect_endpoints: Optional[list[Ec2InstanceConnectEndpoint]] = Field(
        default=UNSET, alias="InstanceConnectEndpoints"
    )
    """Information about the EC2 Instance Connect Endpoints."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeInstanceConnectEndpointsResultDict(TypedDict):
    instance_connect_endpoints: NotRequired[list[Ec2InstanceConnectEndpointDict]]
    next_token: NotRequired[str]
