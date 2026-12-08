from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.internet_gateway_exclusion_mode import InternetGatewayExclusionModeOrStr
from .enums.state_amazon_elastic_compute_cloud_vpc_block_public_access_exclusion_api import (
    StateAmazonElasticComputeCloudVpcBlockPublicAccessExclusionApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class VpcBlockPublicAccessExclusion(SdkBaseModel):
    exclusion_id: Optional[str] = Field(default=UNSET, alias="ExclusionId")
    """The ID of the exclusion."""

    internet_gateway_exclusion_mode: Optional[InternetGatewayExclusionModeOrStr] = Field(
        default=UNSET, alias="InternetGatewayExclusionMode"
    )
    """The exclusion mode for internet gateway traffic. allow-bidirectional: Allow all internet traffic to and from the
    excluded VPCs and subnets. allow-egress: Allow outbound internet traffic from the excluded VPCs and subnets. Block
    inbound internet traffic to the excluded VPCs and subnets. Only applies when VPC Block Public Access is set to
    Bidirectional."""

    resource_arn: Optional[str] = Field(default=UNSET, alias="ResourceArn")
    """The ARN of the exclusion."""

    state: Optional[StateAmazonElasticComputeCloudVpcBlockPublicAccessExclusionApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the exclusion."""

    reason: Optional[str] = Field(default=UNSET, alias="Reason")
    """The reason for the current exclusion state."""

    creation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTimestamp")
    """When the exclusion was created."""

    last_update_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUpdateTimestamp")
    """When the exclusion was last updated."""

    deletion_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DeletionTimestamp")
    """When the exclusion was deleted."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """tag - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag
    value as the filter value. For example, to find all resources that have a tag with the key Owner and the value
    TeamA, specify tag:Owner for the filter name and TeamA for the filter value."""


class VpcBlockPublicAccessExclusionDict(TypedDict):
    exclusion_id: NotRequired[str]
    internet_gateway_exclusion_mode: NotRequired[InternetGatewayExclusionModeOrStr]
    resource_arn: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudVpcBlockPublicAccessExclusionApiOrStr]
    reason: NotRequired[str]
    creation_timestamp: NotRequired[RFC3339DateTime]
    last_update_timestamp: NotRequired[RFC3339DateTime]
    deletion_timestamp: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
