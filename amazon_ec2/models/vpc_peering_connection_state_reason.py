from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_elastic_compute_cloud_vpc_peering_connection_api import (
    CodeAmazonElasticComputeCloudVpcPeeringConnectionApiOrStr,
)


class VpcPeeringConnectionStateReason(SdkBaseModel):
    code: Optional[CodeAmazonElasticComputeCloudVpcPeeringConnectionApiOrStr] = Field(default=UNSET, alias="Code")
    """The status of the VPC peering connection."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message that provides more information about the status, if applicable."""


class VpcPeeringConnectionStateReasonDict(TypedDict):
    code: NotRequired[CodeAmazonElasticComputeCloudVpcPeeringConnectionApiOrStr]
    message: NotRequired[str]
