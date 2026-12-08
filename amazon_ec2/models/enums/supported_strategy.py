from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedStrategy(str, Enum):
    CLUSTER = "cluster"
    PARTITION = "partition"
    SPREAD = "spread"

    __str__ = str.__str__


SupportedStrategyOrStr: TypeAlias = Annotated[SupportedStrategy | str, open_enum_validator(SupportedStrategy)]
