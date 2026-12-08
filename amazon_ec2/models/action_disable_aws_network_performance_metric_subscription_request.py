from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.metric_variant_gyodbk import MetricVariantGyodbkOrStr
from .enums.statistic_variant_jxrggu import StatisticVariantJxrgguOrStr


class ActionDisableAwsNetworkPerformanceMetricSubscriptionRequest(SdkBaseModel):
    action: Literal["DisableAwsNetworkPerformanceMetricSubscription"] = Field(
        default="DisableAwsNetworkPerformanceMetricSubscription", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The source Region or Availability Zone that the metric subscription is disabled for. For example, us-east-1."""

    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """The target Region or Availability Zone that the metric subscription is disabled for. For example, eu-north-1."""

    metric: Optional[MetricVariantGyodbkOrStr] = Field(default=UNSET, alias="Metric")
    """The metric used for the disabled subscription."""

    statistic: Optional[StatisticVariantJxrgguOrStr] = Field(default=UNSET, alias="Statistic")
    """The statistic used for the disabled subscription."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDisableAwsNetworkPerformanceMetricSubscriptionRequestDict(TypedDict):
    action: Literal["DisableAwsNetworkPerformanceMetricSubscription"]
    version: Literal["2016-11-15"]
    source: NotRequired[str]
    destination: NotRequired[str]
    metric: NotRequired[MetricVariantGyodbkOrStr]
    statistic: NotRequired[StatisticVariantJxrgguOrStr]
    dry_run: NotRequired[bool]
