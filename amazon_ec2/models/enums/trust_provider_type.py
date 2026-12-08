from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustProviderType(str, Enum):
    """The type of the device trust provider. Possible values include: crowdstrike - CrowdStrike device trust provider.
    jamf - Jamf device trust provider. jumpcloud - JumpCloud device trust provider."""

    CROWDSTRIKE = "crowdstrike"
    JAMF = "jamf"
    JUMPCLOUD = "jumpcloud"

    __str__ = str.__str__


TrustProviderTypeOrStr: TypeAlias = Annotated[TrustProviderType | str, open_enum_validator(TrustProviderType)]
