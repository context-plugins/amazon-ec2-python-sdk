from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .vpc_amazon_elastic_compute_cloud_vpc_api import (
    VpcAmazonElasticComputeCloudVpcApi,
    VpcAmazonElasticComputeCloudVpcApiDict,
)


class CreateVpcResult(SdkBaseModel):
    vpc: Optional[VpcAmazonElasticComputeCloudVpcApi] = Field(default=UNSET, alias="Vpc")


class CreateVpcResultDict(TypedDict):
    vpc: NotRequired[VpcAmazonElasticComputeCloudVpcApiDict]
