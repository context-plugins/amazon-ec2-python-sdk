from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceTenancyVariantUswtzl(str, Enum):
    """The tenancy of the instance."""

    DEFAULT = "default"
    DEDICATED = "dedicated"
    HOST = "host"

    __str__ = str.__str__


InstanceTenancyVariantUswtzlOrStr: TypeAlias = Annotated[
    InstanceTenancyVariantUswtzl | str, open_enum_validator(InstanceTenancyVariantUswtzl)
]
