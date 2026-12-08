from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HypervisorAmazonElasticComputeCloudInstancesApi(str, Enum):
    """The hypervisor type of the instance. The value xen is used for both Xen and Nitro hypervisors."""

    OVM = "ovm"
    XEN = "xen"

    __str__ = str.__str__


HypervisorAmazonElasticComputeCloudInstancesApiOrStr: TypeAlias = Annotated[
    HypervisorAmazonElasticComputeCloudInstancesApi | str,
    open_enum_validator(HypervisorAmazonElasticComputeCloudInstancesApi),
]
