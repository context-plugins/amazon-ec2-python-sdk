from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RebootMigrationSupport(str, Enum):
    """Indicates whether reboot migration during a user-initiated reboot is supported for instances that have a
    scheduled system-reboot event. For more information, see Enable or disable reboot migration in the Amazon EC2 User
    Guide."""

    UNSUPPORTED = "unsupported"
    SUPPORTED = "supported"

    __str__ = str.__str__


RebootMigrationSupportOrStr: TypeAlias = Annotated[
    RebootMigrationSupport | str, open_enum_validator(RebootMigrationSupport)
]
