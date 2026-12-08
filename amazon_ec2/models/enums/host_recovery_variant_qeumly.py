from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HostRecoveryVariantQeumly(str, Enum):
    """Indicates whether to enable or disable host recovery for the Dedicated Host. For more information, see Host
    recovery in the Amazon EC2 User Guide."""

    ON = "on"
    OFF = "off"

    __str__ = str.__str__


HostRecoveryVariantQeumlyOrStr: TypeAlias = Annotated[
    HostRecoveryVariantQeumly | str, open_enum_validator(HostRecoveryVariantQeumly)
]
