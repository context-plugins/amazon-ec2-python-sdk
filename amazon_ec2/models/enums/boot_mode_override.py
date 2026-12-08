from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BootModeOverride(str, Enum):
    """The boot mode of the new image, which overrides the default boot mode. By default, if you do not specify this
    parameter, the new image inherits the boot-mode from the source instance. A value of uefi indicates that the image
    only supports UEFI boot mode. You can specify this parameter only if the current-instance-boot-mode of the source
    instance is uefi. To find the boot-mode or current-instance-boot-mode of an instance, see DescribeInstances. The
    operating system contained in the AMI must be configured to support the specified boot mode. For more information,
    see Instance launch behavior with"""

    UEFI = "uefi"

    __str__ = str.__str__


BootModeOverrideOrStr: TypeAlias = Annotated[BootModeOverride | str, open_enum_validator(BootModeOverride)]
