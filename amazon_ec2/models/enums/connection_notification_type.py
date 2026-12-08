from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionNotificationType(str, Enum):
    """The type of notification."""

    TOPIC = "Topic"

    __str__ = str.__str__


ConnectionNotificationTypeOrStr: TypeAlias = Annotated[
    ConnectionNotificationType | str, open_enum_validator(ConnectionNotificationType)
]
