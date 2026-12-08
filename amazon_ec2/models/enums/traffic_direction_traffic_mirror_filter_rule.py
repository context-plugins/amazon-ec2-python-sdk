from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrafficDirectionTrafficMirrorFilterRule(str, Enum):
    """The traffic direction assigned to the Traffic Mirror rule."""

    INGRESS = "ingress"
    EGRESS = "egress"

    __str__ = str.__str__


TrafficDirectionTrafficMirrorFilterRuleOrStr: TypeAlias = Annotated[
    TrafficDirectionTrafficMirrorFilterRule | str, open_enum_validator(TrafficDirectionTrafficMirrorFilterRule)
]
