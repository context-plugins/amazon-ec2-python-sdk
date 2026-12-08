from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.internet_gateway_block_mode import InternetGatewayBlockModeOrStr


class ActionModifyVpcBlockPublicAccessOptionsRequest(SdkBaseModel):
    action: Literal["ModifyVpcBlockPublicAccessOptions"] = Field(
        default="ModifyVpcBlockPublicAccessOptions", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    internet_gateway_block_mode: InternetGatewayBlockModeOrStr = Field(alias="InternetGatewayBlockMode")
    """The mode of VPC BPA. off: VPC BPA is not enabled and traffic is allowed to and from internet gateways and
    egress-only internet gateways in this Region. block-bidirectional: Block all traffic to and from internet gateways
    and egress-only internet gateways in this Region (except for excluded VPCs and subnets). block-ingress: Block all
    internet traffic to the VPCs in this Region (except for VPCs or subnets which are excluded). Only traffic to and
    from NAT gateways and egress-only internet gateways is allowed because these gateways only allow outbound
    connections to be established."""


class ActionModifyVpcBlockPublicAccessOptionsRequestDict(TypedDict):
    action: Literal["ModifyVpcBlockPublicAccessOptions"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    internet_gateway_block_mode: InternetGatewayBlockModeOrStr
