from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrafficDirectionVariantAdwutu(str, Enum):
    """The type of traffic to assign to the rule."""

    INGRESS = "ingress"
    EGRESS = "egress"

    __str__ = str.__str__


TrafficDirectionVariantAdwutuOrStr: TypeAlias = Annotated[
    TrafficDirectionVariantAdwutu | str, open_enum_validator(TrafficDirectionVariantAdwutu)
]
