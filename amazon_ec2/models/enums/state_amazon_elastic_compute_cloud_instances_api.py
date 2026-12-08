from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudInstancesApi(str, Enum):
    """The state of the conversion task."""

    ACTIVE = "active"
    CANCELLING = "cancelling"
    CANCELLED = "cancelled"
    COMPLETED = "completed"

    __str__ = str.__str__


StateAmazonElasticComputeCloudInstancesApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudInstancesApi | str, open_enum_validator(StateAmazonElasticComputeCloudInstancesApi)
]
