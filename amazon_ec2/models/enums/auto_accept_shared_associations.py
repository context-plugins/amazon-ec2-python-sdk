from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoAcceptSharedAssociations(str, Enum):
    """Indicates whether to automatically accept cross-account subnet associations that are associated with the transit
    gateway multicast domain."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


AutoAcceptSharedAssociationsOrStr: TypeAlias = Annotated[
    AutoAcceptSharedAssociations | str, open_enum_validator(AutoAcceptSharedAssociations)
]
