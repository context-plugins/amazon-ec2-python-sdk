from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.metric import MetricOrStr
from .enums.period import PeriodOrStr
from .enums.statistic import StatisticOrStr


class Subscription(SdkBaseModel):
    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The Region or Availability Zone that's the source for the subscription. For example, us-east-1."""

    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """The Region or Availability Zone that's the target for the subscription. For example, eu-west-1."""

    metric: Optional[MetricOrStr] = Field(default=UNSET, alias="Metric")
    """The metric used for the subscription."""

    statistic: Optional[StatisticOrStr] = Field(default=UNSET, alias="Statistic")
    """The statistic used for the subscription."""

    period: Optional[PeriodOrStr] = Field(default=UNSET, alias="Period")
    """The data aggregation time for the subscription."""


class SubscriptionDict(TypedDict):
    source: NotRequired[str]
    destination: NotRequired[str]
    metric: NotRequired[MetricOrStr]
    statistic: NotRequired[StatisticOrStr]
    period: NotRequired[PeriodOrStr]
