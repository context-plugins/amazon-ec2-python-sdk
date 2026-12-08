from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MemberType(str, Enum):
    """The member type (for example, static)."""

    STATIC = "static"
    IGMP = "igmp"

    __str__ = str.__str__


MemberTypeOrStr: TypeAlias = Annotated[MemberType | str, open_enum_validator(MemberType)]
