from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LambdaExclusion(str, Enum):
    """Specifies whether to exclude Lambda function traffic from encryption enforcement."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


LambdaExclusionOrStr: TypeAlias = Annotated[LambdaExclusion | str, open_enum_validator(LambdaExclusion)]
