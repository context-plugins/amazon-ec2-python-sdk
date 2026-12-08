from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_without_suppressed import StatusWithoutSuppressedOrStr


class ApplicationStatusSummaryAmazonElasticComputeCloudOperationsApi(SdkBaseModel):
    status: Optional[StatusWithoutSuppressedOrStr] = Field(default=UNSET, alias="Status")
    """The current status."""

    impaired_since: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ImpairedSince")
    """The date and time when the application status became impaired."""


class ApplicationStatusSummaryAmazonElasticComputeCloudOperationsApiDict(TypedDict):
    status: NotRequired[StatusWithoutSuppressedOrStr]
    impaired_since: NotRequired[RFC3339DateTime]
