from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_reserved_instances_listing_api import (
    StateAmazonElasticComputeCloudReservedInstancesListingApiOrStr,
)


class InstanceCount(SdkBaseModel):
    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of listed Reserved Instances in the state specified by the state."""

    state: Optional[StateAmazonElasticComputeCloudReservedInstancesListingApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The states of the listed Reserved Instances."""


class InstanceCountDict(TypedDict):
    instance_count: NotRequired[int]
    state: NotRequired[StateAmazonElasticComputeCloudReservedInstancesListingApiOrStr]
