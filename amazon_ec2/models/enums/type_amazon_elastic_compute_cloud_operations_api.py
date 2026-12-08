from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The type of disk."""

    HDD = "hdd"
    SSD = "ssd"

    __str__ = str.__str__


TypeAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    TypeAmazonElasticComputeCloudOperationsApi | str, open_enum_validator(TypeAmazonElasticComputeCloudOperationsApi)
]
