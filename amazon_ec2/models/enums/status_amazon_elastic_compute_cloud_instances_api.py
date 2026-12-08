from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonElasticComputeCloudInstancesApi(str, Enum):
    """The current status."""

    OK = "ok"
    IMPAIRED = "impaired"
    INSUFFICIENT_DATA = "insufficient-data"
    NOT_APPLICABLE = "not-applicable"
    INITIALIZING = "initializing"

    __str__ = str.__str__


StatusAmazonElasticComputeCloudInstancesApiOrStr: TypeAlias = Annotated[
    StatusAmazonElasticComputeCloudInstancesApi | str, open_enum_validator(StatusAmazonElasticComputeCloudInstancesApi)
]
