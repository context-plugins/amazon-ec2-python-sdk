from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LambdaModel(str, Enum):
    """The exclusion configuration for Lambda service."""

    ENABLING = "enabling"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


LambdaModelOrStr: TypeAlias = Annotated[LambdaModel | str, open_enum_validator(LambdaModel)]
