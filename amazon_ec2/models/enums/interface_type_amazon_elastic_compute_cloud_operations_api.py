from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterfaceTypeAmazonElasticComputeCloudOperationsApi(str, Enum):
    INTERFACE = "interface"
    EFA = "efa"
    EFA_ONLY = "efa-only"
    SECONDARY = "secondary"

    __str__ = str.__str__


InterfaceTypeAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    InterfaceTypeAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(InterfaceTypeAmazonElasticComputeCloudOperationsApi),
]
