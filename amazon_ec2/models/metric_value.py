from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.metric_metric_value import MetricMetricValueOrStr


class MetricValue(SdkBaseModel):
    metric: Optional[MetricMetricValueOrStr] = Field(default=UNSET, alias="Metric")
    """The name of the metric."""

    value: Optional[float] = Field(default=UNSET, alias="Value")
    """The numerical value of the metric for the specified statistic and time period."""


class MetricValueDict(TypedDict):
    metric: NotRequired[MetricMetricValueOrStr]
    value: NotRequired[float]
