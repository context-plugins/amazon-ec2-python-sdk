from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVolumeAttachment(str, Enum):
    """The attachment state of the volume."""

    ATTACHING = "attaching"
    ATTACHED = "attached"
    DETACHING = "detaching"
    DETACHED = "detached"
    BUSY = "busy"

    __str__ = str.__str__


StateVolumeAttachmentOrStr: TypeAlias = Annotated[
    StateVolumeAttachment | str, open_enum_validator(StateVolumeAttachment)
]
