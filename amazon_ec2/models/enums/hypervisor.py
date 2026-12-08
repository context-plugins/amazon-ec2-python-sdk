from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Hypervisor(str, Enum):
    """The hypervisor type of the image. Only xen is supported. ovm is not supported."""

    OVM = "ovm"
    XEN = "xen"

    __str__ = str.__str__


HypervisorOrStr: TypeAlias = Annotated[Hypervisor | str, open_enum_validator(Hypervisor)]
