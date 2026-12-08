from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationTypeAmazonElasticComputeCloudImageAttributeApi(str, Enum):
    """The operation type. This parameter can be used only when the Attribute parameter is launchPermission."""

    ADD = "add"
    REMOVE = "remove"

    __str__ = str.__str__


OperationTypeAmazonElasticComputeCloudImageAttributeApiOrStr: TypeAlias = Annotated[
    OperationTypeAmazonElasticComputeCloudImageAttributeApi | str,
    open_enum_validator(OperationTypeAmazonElasticComputeCloudImageAttributeApi),
]
