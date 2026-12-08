from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.platform_amazon_elastic_compute_cloud_instances_api import (
    PlatformAmazonElasticComputeCloudInstancesApiOrStr,
)
from .import_instance_volume_detail_item import ImportInstanceVolumeDetailItem, ImportInstanceVolumeDetailItemDict


class ImportInstanceTaskDetails(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the task."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    platform: Optional[PlatformAmazonElasticComputeCloudInstancesApiOrStr] = Field(default=UNSET, alias="Platform")
    """The instance operating system."""

    volumes: Optional[list[ImportInstanceVolumeDetailItem]] = Field(default=UNSET, alias="Volumes")
    """The volumes."""


class ImportInstanceTaskDetailsDict(TypedDict):
    description: NotRequired[str]
    instance_id: NotRequired[str]
    platform: NotRequired[PlatformAmazonElasticComputeCloudInstancesApiOrStr]
    volumes: NotRequired[list[ImportInstanceVolumeDetailItemDict]]
