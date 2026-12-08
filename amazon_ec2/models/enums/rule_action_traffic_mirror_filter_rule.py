from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleActionTrafficMirrorFilterRule(str, Enum):
    """The action assigned to the Traffic Mirror rule."""

    ACCEPT = "accept"
    REJECT = "reject"

    __str__ = str.__str__


RuleActionTrafficMirrorFilterRuleOrStr: TypeAlias = Annotated[
    RuleActionTrafficMirrorFilterRule | str, open_enum_validator(RuleActionTrafficMirrorFilterRule)
]
