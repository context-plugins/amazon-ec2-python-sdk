from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeVariantXbltgb(str, Enum):
    """The Spot Instance request type. Default: one-time"""

    ONE_TIME = "one-time"
    PERSISTENT = "persistent"

    __str__ = str.__str__


TypeVariantXbltgbOrStr: TypeAlias = Annotated[TypeVariantXbltgb | str, open_enum_validator(TypeVariantXbltgb)]
