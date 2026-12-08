from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMacSystemIntegrityProtectionConfiguration(str, Enum):
    """Indicates SIP was enabled or disabled by the task."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


StatusMacSystemIntegrityProtectionConfigurationOrStr: TypeAlias = Annotated[
    StatusMacSystemIntegrityProtectionConfiguration | str,
    open_enum_validator(StatusMacSystemIntegrityProtectionConfiguration),
]
