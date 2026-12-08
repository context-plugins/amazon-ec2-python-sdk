from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrafficDirection(str, Enum):
    """The traffic direction assigned to the Traffic Mirror rule."""

    INGRESS = "ingress"
    EGRESS = "egress"

    __str__ = str.__str__


TrafficDirectionOrStr: TypeAlias = Annotated[TrafficDirection | str, open_enum_validator(TrafficDirection)]
