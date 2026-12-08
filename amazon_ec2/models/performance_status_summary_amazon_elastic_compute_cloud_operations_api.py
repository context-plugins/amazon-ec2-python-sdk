from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_without_suppressed import StatusWithoutSuppressedOrStr


class PerformanceStatusSummaryAmazonElasticComputeCloudOperationsApi(SdkBaseModel):
    status: Optional[StatusWithoutSuppressedOrStr] = Field(default=UNSET, alias="Status")
    """The current status."""

    impaired_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ImpairedSince")
    """The date and time when the performance status became impaired."""

    remediation: Optional[str] = Field(default=UNSET, alias="Remediation")
    """The recommended action to remediate the impaired instance, if one is available. This value is returned only when
    the instance is impaired."""


class PerformanceStatusSummaryAmazonElasticComputeCloudOperationsApiDict(TypedDict):
    status: NotRequired[StatusWithoutSuppressedOrStr]
    impaired_since: NotRequired[RFC3339DateTime]
    remediation: NotRequired[str]
