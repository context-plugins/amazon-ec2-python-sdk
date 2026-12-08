from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_egress_only_internet_gateway_api import (
    StateAmazonElasticComputeCloudEgressOnlyInternetGatewayApiOrStr,
)


class InternetGatewayAttachment(SdkBaseModel):
    state: Optional[StateAmazonElasticComputeCloudEgressOnlyInternetGatewayApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The current state of the attachment. For an internet gateway, the state is available when attached to a VPC;
    otherwise, this value is not returned."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""


class InternetGatewayAttachmentDict(TypedDict):
    state: NotRequired[StateAmazonElasticComputeCloudEgressOnlyInternetGatewayApiOrStr]
    vpc_id: NotRequired[str]
