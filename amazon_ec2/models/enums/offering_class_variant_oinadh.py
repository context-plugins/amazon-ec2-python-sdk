from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OfferingClassVariantOinadh(str, Enum):
    """Describes whether the Reserved Instance is Standard or Convertible."""

    STANDARD = "standard"
    CONVERTIBLE = "convertible"

    __str__ = str.__str__


OfferingClassVariantOinadhOrStr: TypeAlias = Annotated[
    OfferingClassVariantOinadh | str, open_enum_validator(OfferingClassVariantOinadh)
]
