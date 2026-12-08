from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateTrafficMirrorTargetRequest(SdkBaseModel):
    action: Literal["CreateTrafficMirrorTarget"] = Field(default="CreateTrafficMirrorTarget", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The network interface ID that is associated with the target."""

    network_load_balancer_arn: Optional[str] = Field(default=UNSET, alias="NetworkLoadBalancerArn")
    """The Amazon Resource Name (ARN) of the Network Load Balancer that is associated with the target."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the Traffic Mirror target."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the Traffic Mirror target."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""

    gateway_load_balancer_endpoint_id: Optional[str] = Field(default=UNSET, alias="GatewayLoadBalancerEndpointId")
    """The ID of the Gateway Load Balancer endpoint."""


class ActionCreateTrafficMirrorTargetRequestDict(TypedDict):
    action: Literal["CreateTrafficMirrorTarget"]
    version: Literal["2016-11-15"]
    network_interface_id: NotRequired[str]
    network_load_balancer_arn: NotRequired[str]
    description: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
    gateway_load_balancer_endpoint_id: NotRequired[str]
