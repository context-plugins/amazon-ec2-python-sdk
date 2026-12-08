from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HypervisorAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The hypervisor for the instance type."""

    NITRO = "nitro"
    XEN = "xen"

    __str__ = str.__str__


HypervisorAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    HypervisorAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(HypervisorAmazonElasticComputeCloudOperationsApi),
]
