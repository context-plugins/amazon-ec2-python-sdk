from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonElasticComputeCloudClientVpnRouteApi(str, Enum):
    """The state of the Client VPN endpoint route."""

    CREATING = "creating"
    ACTIVE = "active"
    FAILED = "failed"
    DELETING = "deleting"

    __str__ = str.__str__


CodeAmazonElasticComputeCloudClientVpnRouteApiOrStr: TypeAlias = Annotated[
    CodeAmazonElasticComputeCloudClientVpnRouteApi | str,
    open_enum_validator(CodeAmazonElasticComputeCloudClientVpnRouteApi),
]
