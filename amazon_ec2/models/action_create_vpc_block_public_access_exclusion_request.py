from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.internet_gateway_exclusion_mode import InternetGatewayExclusionModeOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateVpcBlockPublicAccessExclusionRequest(SdkBaseModel):
    action: Literal["CreateVpcBlockPublicAccessExclusion"] = Field(
        default="CreateVpcBlockPublicAccessExclusion", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """A subnet ID."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """A VPC ID."""

    internet_gateway_exclusion_mode: InternetGatewayExclusionModeOrStr = Field(alias="InternetGatewayExclusionMode")
    """The exclusion mode for internet gateway traffic. allow-bidirectional: Allow all internet traffic to and from the
    excluded VPCs and subnets. allow-egress: Allow outbound internet traffic from the excluded VPCs and subnets. Block
    inbound internet traffic to the excluded VPCs and subnets. Only applies when VPC Block Public Access is set to
    Bidirectional."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """tag - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag
    value as the filter value. For example, to find all resources that have a tag with the key Owner and the value
    TeamA, specify tag:Owner for the filter name and TeamA for the filter value."""


class ActionCreateVpcBlockPublicAccessExclusionRequestDict(TypedDict):
    action: Literal["CreateVpcBlockPublicAccessExclusion"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    subnet_id: NotRequired[str]
    vpc_id: NotRequired[str]
    internet_gateway_exclusion_mode: InternetGatewayExclusionModeOrStr
    tag_specifications: NotRequired[list[TagSpecificationDict]]
