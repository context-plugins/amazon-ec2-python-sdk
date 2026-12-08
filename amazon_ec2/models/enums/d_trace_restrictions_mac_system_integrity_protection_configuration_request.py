from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DTraceRestrictionsMacSystemIntegrityProtectionConfigurationRequest(str, Enum):
    """Enables or disables Dtrace Restrictions."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


DTraceRestrictionsMacSystemIntegrityProtectionConfigurationRequestOrStr: TypeAlias = Annotated[
    DTraceRestrictionsMacSystemIntegrityProtectionConfigurationRequest | str,
    open_enum_validator(DTraceRestrictionsMacSystemIntegrityProtectionConfigurationRequest),
]
