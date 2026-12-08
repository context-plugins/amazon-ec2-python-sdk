from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_amazon_elastic_compute_cloud_snapshot_attribute_api import (
    AttributeAmazonElasticComputeCloudSnapshotAttributeApiOrStr,
)


class DescribeSnapshotAttributeRequest(SdkBaseModel):
    attribute: AttributeAmazonElasticComputeCloudSnapshotAttributeApiOrStr = Field(alias="Attribute")
    """The snapshot attribute you would like to view."""

    snapshot_id: str = Field(alias="SnapshotId")
    """The ID of the EBS snapshot."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DescribeSnapshotAttributeRequestDict(TypedDict):
    attribute: AttributeAmazonElasticComputeCloudSnapshotAttributeApiOrStr
    snapshot_id: str
    dry_run: NotRequired[bool]
