from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceTrustProviderTypeVariantQbnwoa(str, Enum):
    """The type of device-based trust provider. This parameter is required when the provider type is device."""

    JAMF = "jamf"
    CROWDSTRIKE = "crowdstrike"
    JUMPCLOUD = "jumpcloud"

    __str__ = str.__str__


DeviceTrustProviderTypeVariantQbnwoaOrStr: TypeAlias = Annotated[
    DeviceTrustProviderTypeVariantQbnwoa | str, open_enum_validator(DeviceTrustProviderTypeVariantQbnwoa)
]
