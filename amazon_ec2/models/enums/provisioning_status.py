from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ProvisioningStatus(str, Enum):
    """The current provisioning status of the VPN tunnel."""

    AVAILABLE = "available"
    PENDING = "pending"
    FAILED = "failed"

    __str__ = str.__str__


ProvisioningStatusOrStr: TypeAlias = Annotated[ProvisioningStatus | str, open_enum_validator(ProvisioningStatus)]
