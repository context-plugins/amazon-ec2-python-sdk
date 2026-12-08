from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VirtualizationTypeAmazonElasticComputeCloudInstancesApi(str, Enum):
    """The virtualization type of the instance."""

    HVM = "hvm"
    PARAVIRTUAL = "paravirtual"

    __str__ = str.__str__


VirtualizationTypeAmazonElasticComputeCloudInstancesApiOrStr: TypeAlias = Annotated[
    VirtualizationTypeAmazonElasticComputeCloudInstancesApi | str,
    open_enum_validator(VirtualizationTypeAmazonElasticComputeCloudInstancesApi),
]
