from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AutoAcceptSharedAttachments(str, Enum):
    """Enable or disable automatic acceptance of attachment requests. Disabled by default."""

    ENABLE = "enable"
    DISABLE = "disable"

    __str__ = str.__str__


AutoAcceptSharedAttachmentsOrStr: TypeAlias = Annotated[
    AutoAcceptSharedAttachments | str, open_enum_validator(AutoAcceptSharedAttachments)
]
