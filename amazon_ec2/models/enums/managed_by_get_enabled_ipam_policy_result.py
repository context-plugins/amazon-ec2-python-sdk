from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ManagedByGetEnabledIpamPolicyResult(str, Enum):
    """The entity that manages the IPAM policy."""

    ACCOUNT = "account"
    DELEGATED_ADMINISTRATOR_FOR_IPAM = "delegated-administrator-for-ipam"

    __str__ = str.__str__


ManagedByGetEnabledIpamPolicyResultOrStr: TypeAlias = Annotated[
    ManagedByGetEnabledIpamPolicyResult | str, open_enum_validator(ManagedByGetEnabledIpamPolicyResult)
]
