from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.metric_variant_uomtvg import MetricVariantUomtvgOrStr
from .enums.statistic_variant_nvgwaw import StatisticVariantNvgwawOrStr


class ActionEnableAwsNetworkPerformanceMetricSubscriptionRequest(SdkBaseModel):
    action: Literal["EnableAwsNetworkPerformanceMetricSubscription"] = Field(
        default="EnableAwsNetworkPerformanceMetricSubscription", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The source Region (like us-east-1) or Availability Zone ID (like use1-az1) that the metric subscription is
    enabled for. If you use Availability Zone IDs, the Source and Destination Availability Zones must be in the same
    Region."""

    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """The target Region (like us-east-2) or Availability Zone ID (like use2-az2) that the metric subscription is
    enabled for. If you use Availability Zone IDs, the Source and Destination Availability Zones must be in the same
    Region."""

    metric: Optional[MetricVariantUomtvgOrStr] = Field(default=UNSET, alias="Metric")
    """The metric used for the enabled subscription."""

    statistic: Optional[StatisticVariantNvgwawOrStr] = Field(default=UNSET, alias="Statistic")
    """The statistic used for the enabled subscription."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionEnableAwsNetworkPerformanceMetricSubscriptionRequestDict(TypedDict):
    action: Literal["EnableAwsNetworkPerformanceMetricSubscription"]
    version: Literal["2016-11-15"]
    source: NotRequired[str]
    destination: NotRequired[str]
    metric: NotRequired[MetricVariantUomtvgOrStr]
    statistic: NotRequired[StatisticVariantNvgwawOrStr]
    dry_run: NotRequired[bool]
