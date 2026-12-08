from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AnnouncementDirection(str, Enum):
    """The direction for the route table announcement."""

    OUTGOING = "outgoing"
    INCOMING = "incoming"

    __str__ = str.__str__


AnnouncementDirectionOrStr: TypeAlias = Annotated[
    AnnouncementDirection | str, open_enum_validator(AnnouncementDirection)
]
