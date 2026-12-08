from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleActionVariantHsxsjk(str, Enum):
    """The action to assign to the rule."""

    ACCEPT = "accept"
    REJECT = "reject"

    __str__ = str.__str__


RuleActionVariantHsxsjkOrStr: TypeAlias = Annotated[
    RuleActionVariantHsxsjk | str, open_enum_validator(RuleActionVariantHsxsjk)
]
