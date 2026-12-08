from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_pool_allocation_amazon_elastic_compute_cloud_operations_api import (
    IpamPoolAllocationAmazonElasticComputeCloudOperationsApi,
    IpamPoolAllocationAmazonElasticComputeCloudOperationsApiDict,
)


class AllocateIpamPoolCidrResult(SdkBaseModel):
    ipam_pool_allocation: Optional[IpamPoolAllocationAmazonElasticComputeCloudOperationsApi] = Field(
        default=UNSET, alias="IpamPoolAllocation"
    )


class AllocateIpamPoolCidrResultDict(TypedDict):
    ipam_pool_allocation: NotRequired[IpamPoolAllocationAmazonElasticComputeCloudOperationsApiDict]
