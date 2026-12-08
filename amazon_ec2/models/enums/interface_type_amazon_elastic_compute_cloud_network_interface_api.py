from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterfaceTypeAmazonElasticComputeCloudNetworkInterfaceApi(str, Enum):
    """The type of network interface. The default is interface. If you specify efa-only, do not assign any IP addresses
    to the network interface. EFA-only network interfaces do not support IP addresses. The only supported values are
    interface, efa, efa-only, and trunk."""

    EFA = "efa"
    EFA_ONLY = "efa-only"
    BRANCH = "branch"
    TRUNK = "trunk"

    __str__ = str.__str__


InterfaceTypeAmazonElasticComputeCloudNetworkInterfaceApiOrStr: TypeAlias = Annotated[
    InterfaceTypeAmazonElasticComputeCloudNetworkInterfaceApi | str,
    open_enum_validator(InterfaceTypeAmazonElasticComputeCloudNetworkInterfaceApi),
]
