from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonElasticComputeCloudDeclarativePoliciesReportApi(str, Enum):
    """The current status of the report."""

    RUNNING = "running"
    CANCELLED = "cancelled"
    COMPLETE = "complete"
    ERROR = "error"

    __str__ = str.__str__


StatusAmazonElasticComputeCloudDeclarativePoliciesReportApiOrStr: TypeAlias = Annotated[
    StatusAmazonElasticComputeCloudDeclarativePoliciesReportApi | str,
    open_enum_validator(StatusAmazonElasticComputeCloudDeclarativePoliciesReportApi),
]
