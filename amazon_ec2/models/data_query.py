from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.metric_amazon_elastic_compute_cloud_operations_api import MetricAmazonElasticComputeCloudOperationsApiOrStr
from .enums.period_amazon_elastic_compute_cloud_operations_api import PeriodAmazonElasticComputeCloudOperationsApiOrStr
from .enums.statistic_amazon_elastic_compute_cloud_operations_api import (
    StatisticAmazonElasticComputeCloudOperationsApiOrStr,
)


class DataQuery(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """A user-defined ID associated with a data query that's returned in the dataResponse identifying the query. For
    example, if you set the Id to MyQuery01in the query, the dataResponse identifies the query as MyQuery01."""

    source: Optional[str] = Field(default=UNSET, alias="Source")
    """The Region or Availability Zone that's the source for the data query. For example, us-east-1."""

    destination: Optional[str] = Field(default=UNSET, alias="Destination")
    """The Region or Availability Zone that's the target for the data query. For example, eu-north-1."""

    metric: Optional[MetricAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="Metric")
    """The metric used for the network performance request."""

    statistic: Optional[StatisticAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="Statistic")
    """The metric data aggregation period, p50, between the specified startDate and endDate. For example, a metric of
    five_minutes is the median of all the data points gathered within those five minutes. p50 is the only supported
    metric."""

    period: Optional[PeriodAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="Period")
    """The aggregation period used for the data query."""


class DataQueryDict(TypedDict):
    id: NotRequired[str]
    source: NotRequired[str]
    destination: NotRequired[str]
    metric: NotRequired[MetricAmazonElasticComputeCloudOperationsApiOrStr]
    statistic: NotRequired[StatisticAmazonElasticComputeCloudOperationsApiOrStr]
    period: NotRequired[PeriodAmazonElasticComputeCloudOperationsApiOrStr]
