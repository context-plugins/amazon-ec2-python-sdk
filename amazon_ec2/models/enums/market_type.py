from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketType(str, Enum):
    ON_DEMAND = "on-demand"

    __str__ = str.__str__


MarketTypeOrStr: TypeAlias = Annotated[MarketType | str, open_enum_validator(MarketType)]
