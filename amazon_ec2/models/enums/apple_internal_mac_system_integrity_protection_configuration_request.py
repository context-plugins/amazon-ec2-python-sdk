from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AppleInternalMacSystemIntegrityProtectionConfigurationRequest(str, Enum):
    """Enables or disables Apple Internal."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


AppleInternalMacSystemIntegrityProtectionConfigurationRequestOrStr: TypeAlias = Annotated[
    AppleInternalMacSystemIntegrityProtectionConfigurationRequest | str,
    open_enum_validator(AppleInternalMacSystemIntegrityProtectionConfigurationRequest),
]
