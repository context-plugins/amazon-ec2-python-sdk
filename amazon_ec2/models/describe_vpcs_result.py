from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_amazon_elastic_compute_cloud_vpc_api import (
    VpcAmazonElasticComputeCloudVpcApi,
    VpcAmazonElasticComputeCloudVpcApiDict,
)


class DescribeVpcsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    vpcs: Optional[list[VpcAmazonElasticComputeCloudVpcApi]] = Field(default=UNSET, alias="Vpcs")
    """Information about the VPCs."""


class DescribeVpcsResultDict(TypedDict):
    next_token: NotRequired[str]
    vpcs: NotRequired[list[VpcAmazonElasticComputeCloudVpcApiDict]]
