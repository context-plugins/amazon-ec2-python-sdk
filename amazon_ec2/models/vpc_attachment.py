from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_vpn_gateway_api import StateAmazonElasticComputeCloudVpnGatewayApiOrStr


class VpcAttachment(SdkBaseModel):
    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""

    state: Optional[StateAmazonElasticComputeCloudVpnGatewayApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of the attachment."""


class VpcAttachmentDict(TypedDict):
    vpc_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudVpnGatewayApiOrStr]
