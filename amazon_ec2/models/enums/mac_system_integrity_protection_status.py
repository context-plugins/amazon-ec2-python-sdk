from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MacSystemIntegrityProtectionStatus(str, Enum):
    """Specifies the overall SIP status for the instance. To enable all SIP settings, specify enabled. To disable all
    SIP settings, specify disabled."""

    ENABLED = "enabled"
    DISABLED = "disabled"

    __str__ = str.__str__


MacSystemIntegrityProtectionStatusOrStr: TypeAlias = Annotated[
    MacSystemIntegrityProtectionStatus | str, open_enum_validator(MacSystemIntegrityProtectionStatus)
]
