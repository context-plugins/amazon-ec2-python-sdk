from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VirtualizationTypeAmazonElasticComputeCloudOperationsApi(str, Enum):
    HVM = "hvm"
    PARAVIRTUAL = "paravirtual"

    __str__ = str.__str__


VirtualizationTypeAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    VirtualizationTypeAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(VirtualizationTypeAmazonElasticComputeCloudOperationsApi),
]
