from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NvramProtectionsMacSystemIntegrityProtectionConfigurationRequest(str, Enum):
    """Enables or disables Nvram Protections."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


NvramProtectionsMacSystemIntegrityProtectionConfigurationRequestOrStr: TypeAlias = Annotated[
    NvramProtectionsMacSystemIntegrityProtectionConfigurationRequest | str,
    open_enum_validator(NvramProtectionsMacSystemIntegrityProtectionConfigurationRequest),
]
