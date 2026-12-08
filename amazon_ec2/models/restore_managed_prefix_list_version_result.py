from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_prefix_list_amazon_elastic_compute_cloud_operations_api import (
    ManagedPrefixListAmazonElasticComputeCloudOperationsApi,
    ManagedPrefixListAmazonElasticComputeCloudOperationsApiDict,
)


class RestoreManagedPrefixListVersionResult(SdkBaseModel):
    prefix_list: Optional[ManagedPrefixListAmazonElasticComputeCloudOperationsApi] = Field(
        default=UNSET, alias="PrefixList"
    )


class RestoreManagedPrefixListVersionResultDict(TypedDict):
    prefix_list: NotRequired[ManagedPrefixListAmazonElasticComputeCloudOperationsApiDict]
