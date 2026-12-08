from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlatformAmazonElasticComputeCloudFleetApi(str, Enum):
    """The value is windows for Windows instances in an EC2 Fleet. Otherwise, the value is blank."""

    WINDOWS = "Windows"

    __str__ = str.__str__


PlatformAmazonElasticComputeCloudFleetApiOrStr: TypeAlias = Annotated[
    PlatformAmazonElasticComputeCloudFleetApi | str, open_enum_validator(PlatformAmazonElasticComputeCloudFleetApi)
]
