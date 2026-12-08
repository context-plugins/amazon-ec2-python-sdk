from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceTrustProviderType(str, Enum):
    """The type of device-based trust provider."""

    JAMF = "jamf"
    CROWDSTRIKE = "crowdstrike"
    JUMPCLOUD = "jumpcloud"

    __str__ = str.__str__


DeviceTrustProviderTypeOrStr: TypeAlias = Annotated[
    DeviceTrustProviderType | str, open_enum_validator(DeviceTrustProviderType)
]
