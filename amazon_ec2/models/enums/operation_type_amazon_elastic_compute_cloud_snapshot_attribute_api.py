from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperationTypeAmazonElasticComputeCloudSnapshotAttributeApi(str, Enum):
    """The type of operation to perform to the attribute."""

    ADD = "add"
    REMOVE = "remove"

    __str__ = str.__str__


OperationTypeAmazonElasticComputeCloudSnapshotAttributeApiOrStr: TypeAlias = Annotated[
    OperationTypeAmazonElasticComputeCloudSnapshotAttributeApi | str,
    open_enum_validator(OperationTypeAmazonElasticComputeCloudSnapshotAttributeApi),
]
