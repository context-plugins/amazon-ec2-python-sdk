from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KextSigningMacSystemIntegrityProtectionConfigurationRequest(str, Enum):
    """Enables or disables Kext Signing."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


KextSigningMacSystemIntegrityProtectionConfigurationRequestOrStr: TypeAlias = Annotated[
    KextSigningMacSystemIntegrityProtectionConfigurationRequest | str,
    open_enum_validator(KextSigningMacSystemIntegrityProtectionConfigurationRequest),
]
