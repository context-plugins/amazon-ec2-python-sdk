from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PeriodAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The aggregation period used for the data query."""

    FIVE_MINUTES = "five-minutes"
    FIFTEEN_MINUTES = "fifteen-minutes"
    ONE_HOUR = "one-hour"
    THREE_HOURS = "three-hours"
    ONE_DAY = "one-day"
    ONE_WEEK = "one-week"

    __str__ = str.__str__


PeriodAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    PeriodAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(PeriodAmazonElasticComputeCloudOperationsApi),
]
