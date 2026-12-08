from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttachmentState(str, Enum):
    """The current attachment state of the appliance."""

    ATTACHING = "attaching"
    ATTACHED = "attached"
    DETACHING = "detaching"
    DETACHED = "detached"
    ATTACH_FAILED = "attach-failed"
    DETACH_FAILED = "detach-failed"

    __str__ = str.__str__


AttachmentStateOrStr: TypeAlias = Annotated[AttachmentState | str, open_enum_validator(AttachmentState)]
