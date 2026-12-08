from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudNetworkInterfacePermissionApi(str, Enum):
    """The state of the permission."""

    PENDING = "pending"
    GRANTED = "granted"
    REVOKING = "revoking"
    REVOKED = "revoked"

    __str__ = str.__str__


StateAmazonElasticComputeCloudNetworkInterfacePermissionApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudNetworkInterfacePermissionApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudNetworkInterfacePermissionApi),
]
