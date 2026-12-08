from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceHealth(str, Enum):
    """The health status of the instance. If the status of either the instance status check or the system status check
    is impaired, the health status of the instance is unhealthy. Otherwise, the health status is healthy."""

    HEALTHY = "healthy"
    UNHEALTHY = "unhealthy"

    __str__ = str.__str__


InstanceHealthOrStr: TypeAlias = Annotated[InstanceHealth | str, open_enum_validator(InstanceHealth)]
