from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MetricAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The metric used for the network performance request."""

    AGGREGATE_LATENCY = "aggregate-latency"

    __str__ = str.__str__


MetricAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    MetricAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(MetricAmazonElasticComputeCloudOperationsApi),
]
