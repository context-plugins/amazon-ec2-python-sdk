from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.metric_amazon_elastic_compute_cloud_operations_api import MetricAmazonElasticComputeCloudOperationsApiOrStr
from .enums.period_data_response import PeriodDataResponseOrStr
from .enums.statistic_data_response import StatisticDataResponseOrStr
from .metric_point import MetricPoint, MetricPointDict


class DataResponse(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID passed in the DataQuery."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The Region or Availability Zone that's the source for the data query. For example, us-east-1."""

    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """The Region or Availability Zone that's the destination for the data query. For example, eu-west-1."""

    metric: Optional[MetricAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="Metric")
    """The metric used for the network performance request."""

    statistic: Optional[StatisticDataResponseOrStr] = Field(default=UNSET, alias="Statistic")
    """The statistic used for the network performance request."""

    period: Optional[PeriodDataResponseOrStr] = Field(default=UNSET, alias="Period")
    """The period used for the network performance request."""

    metric_points: Optional[list[MetricPoint]] = Field(default=UNSET, alias="MetricPoints")
    """A list of MetricPoint objects."""


class DataResponseDict(TypedDict):
    id: NotRequired[str]
    source: NotRequired[str]
    destination: NotRequired[str]
    metric: NotRequired[MetricAmazonElasticComputeCloudOperationsApiOrStr]
    statistic: NotRequired[StatisticDataResponseOrStr]
    period: NotRequired[PeriodDataResponseOrStr]
    metric_points: NotRequired[list[MetricPointDict]]
