from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonElasticComputeCloudSecondaryNetworkApi(str, Enum):
    """The type of the secondary network."""

    RDMA = "rdma"

    __str__ = str.__str__


TypeAmazonElasticComputeCloudSecondaryNetworkApiOrStr: TypeAlias = Annotated[
    TypeAmazonElasticComputeCloudSecondaryNetworkApi | str,
    open_enum_validator(TypeAmazonElasticComputeCloudSecondaryNetworkApi),
]
