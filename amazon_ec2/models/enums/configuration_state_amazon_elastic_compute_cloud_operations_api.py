from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfigurationStateAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The current state of the service link virtual interface."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


ConfigurationStateAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    ConfigurationStateAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(ConfigurationStateAmazonElasticComputeCloudOperationsApi),
]
