from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceTrustProvider(str, Enum):
    JAMF = "jamf"
    CROWDSTRIKE = "crowdstrike"
    JUMPCLOUD = "jumpcloud"

    __str__ = str.__str__


DeviceTrustProviderOrStr: TypeAlias = Annotated[DeviceTrustProvider | str, open_enum_validator(DeviceTrustProvider)]
