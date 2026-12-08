from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudIpamInternetRegistryAssociationApi(str, Enum):
    """The state of the internet registry association. Valid values: pending-activation | pending-enable |
    create-in-progress | create-failed | enable-in-progress | enable-complete | enable-failed | delete-in-progress |
    delete-complete | delete-failed."""

    PENDING_ENABLE = "pending-enable"
    CREATE_IN_PROGRESS = "create-in-progress"
    CREATE_FAILED = "create-failed"
    ENABLE_IN_PROGRESS = "enable-in-progress"
    ENABLE_COMPLETE = "enable-complete"
    ENABLE_FAILED = "enable-failed"
    DISABLE_IN_PROGRESS = "disable-in-progress"
    DISABLE_COMPLETE = "disable-complete"
    DISABLE_FAILED = "disable-failed"
    DELETE_IN_PROGRESS = "delete-in-progress"
    DELETE_COMPLETE = "delete-complete"
    DELETE_FAILED = "delete-failed"

    __str__ = str.__str__


StateAmazonElasticComputeCloudIpamInternetRegistryAssociationApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudIpamInternetRegistryAssociationApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudIpamInternetRegistryAssociationApi),
]
