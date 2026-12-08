from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The operation to perform when evaluating this condition. Valid values include equals, not-equals, contains, and
    not-contains."""

    EQUALS = "equals"
    NOT_EQUALS = "not-equals"
    SUBNET_OF = "subnet-of"

    __str__ = str.__str__


OperationAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    OperationAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(OperationAmazonElasticComputeCloudOperationsApi),
]
