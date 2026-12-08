from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonElasticComputeCloudIpamScopeApi(str, Enum):
    """The type of external authority."""

    INFOBLOX = "infoblox"

    __str__ = str.__str__


TypeAmazonElasticComputeCloudIpamScopeApiOrStr: TypeAlias = Annotated[
    TypeAmazonElasticComputeCloudIpamScopeApi | str, open_enum_validator(TypeAmazonElasticComputeCloudIpamScopeApi)
]
