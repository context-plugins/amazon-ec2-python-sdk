from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Scope(str, Enum):
    """Whether the Reserved Instance is applied to instances in a Region or instances in a specific Availability
    Zone."""

    AVAILABILITY_ZONE = "Availability Zone"
    REGION = "Region"

    __str__ = str.__str__


ScopeOrStr: TypeAlias = Annotated[Scope | str, open_enum_validator(Scope)]
