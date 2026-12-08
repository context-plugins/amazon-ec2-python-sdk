from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeClientVpnConnectionStatus(str, Enum):
    """The state of the client connection."""

    ACTIVE = "active"
    FAILED_TO_TERMINATE = "failed-to-terminate"
    TERMINATING = "terminating"
    TERMINATED = "terminated"

    __str__ = str.__str__


CodeClientVpnConnectionStatusOrStr: TypeAlias = Annotated[
    CodeClientVpnConnectionStatus | str, open_enum_validator(CodeClientVpnConnectionStatus)
]
