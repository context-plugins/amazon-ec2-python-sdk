from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSecondaryInterfaceAttachment(str, Enum):
    """The attachment state."""

    ATTACHING = "attaching"
    ATTACHED = "attached"
    DETACHING = "detaching"
    DETACHED = "detached"

    __str__ = str.__str__


StatusSecondaryInterfaceAttachmentOrStr: TypeAlias = Annotated[
    StatusSecondaryInterfaceAttachment | str, open_enum_validator(StatusSecondaryInterfaceAttachment)
]
