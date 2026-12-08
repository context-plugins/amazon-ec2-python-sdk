from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnableAwsNetworkPerformanceMetricSubscriptionResult(SdkBaseModel):
    output: Optional[bool] = Field(default=UNSET, alias="Output")
    """Indicates whether the subscribe action was successful."""


class EnableAwsNetworkPerformanceMetricSubscriptionResultDict(TypedDict):
    output: NotRequired[bool]
