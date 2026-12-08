from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceTenancyVariantVharjs(str, Enum):
    """The tenancy of the instances covered by the reservation. A Reserved Instance with a tenancy of dedicated is
    applied to instances that run in a VPC on single-tenant hardware (i.e., Dedicated Instances). Important: The host
    value cannot be used with this parameter. Use the default or dedicated values only. Default: default"""

    DEFAULT = "default"
    DEDICATED = "dedicated"
    HOST = "host"

    __str__ = str.__str__


InstanceTenancyVariantVharjsOrStr: TypeAlias = Annotated[
    InstanceTenancyVariantVharjs | str, open_enum_validator(InstanceTenancyVariantVharjs)
]
