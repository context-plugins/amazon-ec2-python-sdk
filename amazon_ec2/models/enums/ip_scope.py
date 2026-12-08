from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpScope(str, Enum):
    """The IP scope used for the health check."""

    PRIVATE = "private"

    __str__ = str.__str__


IpScopeOrStr: TypeAlias = Annotated[IpScope | str, open_enum_validator(IpScope)]
