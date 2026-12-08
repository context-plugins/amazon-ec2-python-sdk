from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_amazon_elastic_compute_cloud_operations_api import TypeAmazonElasticComputeCloudOperationsApiOrStr


class DiskInfo(SdkBaseModel):
    size_in_gb: Optional[int] = Field(default=UNSET, alias="SizeInGB")
    """The size of the disk in GB."""

    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of disks with this configuration."""

    type_: Optional[TypeAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of disk."""


class DiskInfoDict(TypedDict):
    size_in_gb: NotRequired[int]
    count: NotRequired[int]
    type_: NotRequired[TypeAmazonElasticComputeCloudOperationsApiOrStr]
