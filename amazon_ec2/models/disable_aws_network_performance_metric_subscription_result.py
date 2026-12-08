from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableAwsNetworkPerformanceMetricSubscriptionResult(SdkBaseModel):
    output: Optional[bool] = Field(default=UNSET, alias="Output")
    """Indicates whether the unsubscribe action was successful."""


class DisableAwsNetworkPerformanceMetricSubscriptionResultDict(TypedDict):
    output: NotRequired[bool]
