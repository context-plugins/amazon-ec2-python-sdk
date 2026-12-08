from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_resource_discovery_association_amazon_elastic_compute_cloud_operations_api import (
    IpamResourceDiscoveryAssociationAmazonElasticComputeCloudOperationsApi,
    IpamResourceDiscoveryAssociationAmazonElasticComputeCloudOperationsApiDict,
)


class DescribeIpamResourceDiscoveryAssociationsResult(SdkBaseModel):
    ipam_resource_discovery_associations: Optional[
        list[IpamResourceDiscoveryAssociationAmazonElasticComputeCloudOperationsApi]
    ] = Field(default=UNSET, alias="IpamResourceDiscoveryAssociations")
    """The resource discovery associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeIpamResourceDiscoveryAssociationsResultDict(TypedDict):
    ipam_resource_discovery_associations: NotRequired[
        list[IpamResourceDiscoveryAssociationAmazonElasticComputeCloudOperationsApiDict]
    ]
    next_token: NotRequired[str]
