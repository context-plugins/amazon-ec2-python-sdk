from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonElasticComputeCloudVerifiedAccessEndpointApi(str, Enum):
    """The status code of the Verified Access endpoint."""

    PENDING = "pending"
    ACTIVE = "active"
    UPDATING = "updating"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


CodeAmazonElasticComputeCloudVerifiedAccessEndpointApiOrStr: TypeAlias = Annotated[
    CodeAmazonElasticComputeCloudVerifiedAccessEndpointApi | str,
    open_enum_validator(CodeAmazonElasticComputeCloudVerifiedAccessEndpointApi),
]
