from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVgwTelemetry(str, Enum):
    """The status of the VPN tunnel."""

    UP = "UP"
    DOWN = "DOWN"

    __str__ = str.__str__


StatusVgwTelemetryOrStr: TypeAlias = Annotated[StatusVgwTelemetry | str, open_enum_validator(StatusVgwTelemetry)]
