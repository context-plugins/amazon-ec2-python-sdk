from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusElasticGpuHealth(str, Enum):
    """The health status."""

    OK = "OK"
    IMPAIRED = "IMPAIRED"

    __str__ = str.__str__


StatusElasticGpuHealthOrStr: TypeAlias = Annotated[
    StatusElasticGpuHealth | str, open_enum_validator(StatusElasticGpuHealth)
]
