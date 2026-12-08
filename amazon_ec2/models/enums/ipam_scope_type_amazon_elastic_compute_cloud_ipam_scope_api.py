from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpamScopeTypeAmazonElasticComputeCloudIpamScopeApi(str, Enum):
    """The type of the scope."""

    PUBLIC = "public"
    PRIVATE = "private"

    __str__ = str.__str__


IpamScopeTypeAmazonElasticComputeCloudIpamScopeApiOrStr: TypeAlias = Annotated[
    IpamScopeTypeAmazonElasticComputeCloudIpamScopeApi | str,
    open_enum_validator(IpamScopeTypeAmazonElasticComputeCloudIpamScopeApi),
]
