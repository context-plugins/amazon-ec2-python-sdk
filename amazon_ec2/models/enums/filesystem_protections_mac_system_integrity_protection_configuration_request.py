from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilesystemProtectionsMacSystemIntegrityProtectionConfigurationRequest(str, Enum):
    """Enables or disables Filesystem Protections."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


FilesystemProtectionsMacSystemIntegrityProtectionConfigurationRequestOrStr: TypeAlias = Annotated[
    FilesystemProtectionsMacSystemIntegrityProtectionConfigurationRequest | str,
    open_enum_validator(FilesystemProtectionsMacSystemIntegrityProtectionConfigurationRequest),
]
