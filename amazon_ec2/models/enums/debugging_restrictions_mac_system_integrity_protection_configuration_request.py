from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DebuggingRestrictionsMacSystemIntegrityProtectionConfigurationRequest(str, Enum):
    """Enables or disables Debugging Restrictions."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


DebuggingRestrictionsMacSystemIntegrityProtectionConfigurationRequestOrStr: TypeAlias = Annotated[
    DebuggingRestrictionsMacSystemIntegrityProtectionConfigurationRequest | str,
    open_enum_validator(DebuggingRestrictionsMacSystemIntegrityProtectionConfigurationRequest),
]
