from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatisticAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The metric data aggregation period, p50, between the specified startDate and endDate. For example, a metric of
    five_minutes is the median of all the data points gathered within those five minutes. p50 is the only supported
    metric."""

    P50 = "p50"

    __str__ = str.__str__


StatisticAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    StatisticAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(StatisticAmazonElasticComputeCloudOperationsApi),
]
