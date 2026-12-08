from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_status_details import EbsStatusDetails, EbsStatusDetailsDict
from .enums.status_amazon_elastic_compute_cloud_instances_api import StatusAmazonElasticComputeCloudInstancesApiOrStr


class EbsStatusSummary(SdkBaseModel):
    details: Optional[list[EbsStatusDetails]] = Field(default=UNSET, alias="Details")
    """Details about the attached EBS status check for an instance."""

    status: Optional[StatusAmazonElasticComputeCloudInstancesApiOrStr] = Field(default=UNSET, alias="Status")
    """The current status."""


class EbsStatusSummaryDict(TypedDict):
    details: NotRequired[list[EbsStatusDetailsDict]]
    status: NotRequired[StatusAmazonElasticComputeCloudInstancesApiOrStr]
