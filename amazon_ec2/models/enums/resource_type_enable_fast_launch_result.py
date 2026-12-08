from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeEnableFastLaunchResult(str, Enum):
    """The type of resource that was defined for pre-provisioning the AMI for Windows fast launch."""

    SNAPSHOT = "snapshot"

    __str__ = str.__str__


ResourceTypeEnableFastLaunchResultOrStr: TypeAlias = Annotated[
    ResourceTypeEnableFastLaunchResult | str, open_enum_validator(ResourceTypeEnableFastLaunchResult)
]
