from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OfferingClass(str, Enum):
    """The offering class of the Reserved Instance. Can be standard or convertible."""

    STANDARD = "standard"
    CONVERTIBLE = "convertible"

    __str__ = str.__str__


OfferingClassOrStr: TypeAlias = Annotated[OfferingClass | str, open_enum_validator(OfferingClass)]
