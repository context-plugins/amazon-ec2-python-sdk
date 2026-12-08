from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConnectionNotificationState(str, Enum):
    """The state of the notification."""

    ENABLED = "Enabled"
    DISABLED = "Disabled"

    __str__ = str.__str__


ConnectionNotificationStateOrStr: TypeAlias = Annotated[
    ConnectionNotificationState | str, open_enum_validator(ConnectionNotificationState)
]
