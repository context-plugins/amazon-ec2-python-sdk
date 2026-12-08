from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_elastic_compute_cloud_instances_api import StatusAmazonElasticComputeCloudInstancesApiOrStr


class ApplicationStatusSummary(SdkBaseModel):
    status: Optional[StatusAmazonElasticComputeCloudInstancesApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status."""

    impaired_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ImpairedSince")
    """The date and time when the application status became impaired."""


class ApplicationStatusSummaryDict(TypedDict):
    status: NotRequired[StatusAmazonElasticComputeCloudInstancesApiOrStr]
    impaired_since: NotRequired[RFC3339DateTime]
