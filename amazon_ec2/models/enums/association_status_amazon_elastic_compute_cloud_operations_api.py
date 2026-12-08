from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AssociationStatusAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The association status."""

    ASSOCIATED = "associated"
    DISASSOCIATED = "disassociated"

    __str__ = str.__str__


AssociationStatusAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    AssociationStatusAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(AssociationStatusAmazonElasticComputeCloudOperationsApi),
]
