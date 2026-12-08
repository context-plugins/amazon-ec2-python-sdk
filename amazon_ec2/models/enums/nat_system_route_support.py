from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NatSystemRouteSupport(str, Enum):
    """Specifies whether the transit gateway installs routes for the NAT CIDRs in the route tables to which the
    attachment propagates."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


NatSystemRouteSupportOrStr: TypeAlias = Annotated[
    NatSystemRouteSupport | str, open_enum_validator(NatSystemRouteSupport)
]
