from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformAmazonElasticComputeCloudInstancesApi(str, Enum):
    """The instance operating system."""

    WINDOWS = "Windows"

    __str__ = str.__str__


PlatformAmazonElasticComputeCloudInstancesApiOrStr: TypeAlias = Annotated[
    PlatformAmazonElasticComputeCloudInstancesApi | str,
    open_enum_validator(PlatformAmazonElasticComputeCloudInstancesApi),
]
