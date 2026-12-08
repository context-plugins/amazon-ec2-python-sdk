from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HttpTokensAmazonElasticComputeCloudOperationsApi(str, Enum):
    """Indicates whether IMDSv2 is required. optional – IMDSv2 is optional, which means that you can use either IMDSv2
    or IMDSv1. required – IMDSv2 is required, which means that IMDSv1 is disabled, and you must use IMDSv2."""

    OPTIONAL = "optional"
    REQUIRED = "required"

    __str__ = str.__str__


HttpTokensAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    HttpTokensAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(HttpTokensAmazonElasticComputeCloudOperationsApi),
]
