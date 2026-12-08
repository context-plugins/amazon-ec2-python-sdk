from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllowsMultipleInstanceTypes(str, Enum):
    """Indicates whether the Dedicated Host supports multiple instance types of the same instance family. If the value
    is on, the Dedicated Host supports multiple instance types in the instance family. If the value is off, the
    Dedicated Host supports a single instance type only."""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


AllowsMultipleInstanceTypesOrStr: TypeAlias = Annotated[
    AllowsMultipleInstanceTypes | str, open_enum_validator(AllowsMultipleInstanceTypes)
]
