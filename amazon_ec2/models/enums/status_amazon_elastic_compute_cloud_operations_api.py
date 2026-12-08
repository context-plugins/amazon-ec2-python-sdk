from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The current instance-level application status. This status is derived from application status checks with
    Aggregation set to included. Possible values: ok – All included checks passed. impaired – At least one included
    check failed. initializing – At least one included check is initializing, and no included check is impaired.
    insufficient-data – At least one included check has insufficient data, and no included check is impaired or
    initializing. not-applicable – No checks with Aggregation set to included apply to the instance. suppressed –
    Application status reporting is suppressed for the inst"""

    OK = "ok"
    IMPAIRED = "impaired"
    INITIALIZING = "initializing"
    INSUFFICIENT_DATA = "insufficient-data"
    NOT_APPLICABLE = "not-applicable"
    SUPPRESSED = "suppressed"

    __str__ = str.__str__


StatusAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    StatusAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(StatusAmazonElasticComputeCloudOperationsApi),
]
