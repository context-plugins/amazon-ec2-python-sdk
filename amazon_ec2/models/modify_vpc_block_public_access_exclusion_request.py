from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.internet_gateway_exclusion_mode import InternetGatewayExclusionModeOrStr


class ModifyVpcBlockPublicAccessExclusionRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    exclusion_id: str = Field(alias="ExclusionId")
    """The ID of an exclusion."""

    internet_gateway_exclusion_mode: InternetGatewayExclusionModeOrStr = Field(alias="InternetGatewayExclusionMode")
    """The exclusion mode for internet gateway traffic. allow-bidirectional: Allow all internet traffic to and from the
    excluded VPCs and subnets. allow-egress: Allow outbound internet traffic from the excluded VPCs and subnets. Block
    inbound internet traffic to the excluded VPCs and subnets. Only applies when VPC Block Public Access is set to
    Bidirectional."""


class ModifyVpcBlockPublicAccessExclusionRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    exclusion_id: str
    internet_gateway_exclusion_mode: InternetGatewayExclusionModeOrStr
