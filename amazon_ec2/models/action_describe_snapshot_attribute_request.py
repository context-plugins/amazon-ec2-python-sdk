from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_amazon_elastic_compute_cloud_snapshot_attribute_api import (
    AttributeAmazonElasticComputeCloudSnapshotAttributeApiOrStr,
)


class ActionDescribeSnapshotAttributeRequest(SdkBaseModel):
    action: Literal["DescribeSnapshotAttribute"] = Field(default="DescribeSnapshotAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    attribute: AttributeAmazonElasticComputeCloudSnapshotAttributeApiOrStr = Field(alias="Attribute")
    """The snapshot attribute you would like to view."""

    snapshot_id: str = Field(alias="SnapshotId")
    """The ID of the EBS snapshot."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeSnapshotAttributeRequestDict(TypedDict):
    action: Literal["DescribeSnapshotAttribute"]
    version: Literal["2016-11-15"]
    attribute: AttributeAmazonElasticComputeCloudSnapshotAttributeApiOrStr
    snapshot_id: str
    dry_run: NotRequired[bool]
