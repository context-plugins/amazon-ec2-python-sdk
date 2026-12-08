from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.group_amazon_elastic_compute_cloud_snapshot_attribute_api import (
    GroupAmazonElasticComputeCloudSnapshotAttributeApiOrStr,
)


class CreateVolumePermission(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The ID of the Amazon Web Services account to be added or removed."""

    group: Optional[GroupAmazonElasticComputeCloudSnapshotAttributeApiOrStr] = Field(default=UNSET, alias="Group")
    """The group to be added or removed. The possible value is all."""


class CreateVolumePermissionDict(TypedDict):
    user_id: NotRequired[str]
    group: NotRequired[GroupAmazonElasticComputeCloudSnapshotAttributeApiOrStr]
