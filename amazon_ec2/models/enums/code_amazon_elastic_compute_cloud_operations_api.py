from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The state of the authorization rule."""

    AUTHORIZING = "authorizing"
    ACTIVE = "active"
    FAILED = "failed"
    REVOKING = "revoking"

    __str__ = str.__str__


CodeAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    CodeAmazonElasticComputeCloudOperationsApi | str, open_enum_validator(CodeAmazonElasticComputeCloudOperationsApi)
]
