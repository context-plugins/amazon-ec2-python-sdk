from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeDescribeFastLaunchImagesSuccessItem(str, Enum):
    """The resource type that Amazon EC2 uses for pre-provisioning the Windows AMI. Supported values include:
    snapshot."""

    SNAPSHOT = "snapshot"

    __str__ = str.__str__


ResourceTypeDescribeFastLaunchImagesSuccessItemOrStr: TypeAlias = Annotated[
    ResourceTypeDescribeFastLaunchImagesSuccessItem | str,
    open_enum_validator(ResourceTypeDescribeFastLaunchImagesSuccessItem),
]
