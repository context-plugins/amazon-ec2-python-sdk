from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BaseSystemMacSystemIntegrityProtectionConfigurationRequest(str, Enum):
    """Enables or disables Base System."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


BaseSystemMacSystemIntegrityProtectionConfigurationRequestOrStr: TypeAlias = Annotated[
    BaseSystemMacSystemIntegrityProtectionConfigurationRequest | str,
    open_enum_validator(BaseSystemMacSystemIntegrityProtectionConfigurationRequest),
]
