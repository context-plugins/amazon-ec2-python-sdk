from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StaticSourcesSupport(str, Enum):
    """Specify whether to enable support for statically configuring multicast group sources for a domain."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


StaticSourcesSupportOrStr: TypeAlias = Annotated[StaticSourcesSupport | str, open_enum_validator(StaticSourcesSupport)]
