from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeDisableFastLaunchResult(str, Enum):
    """The pre-provisioning resource type that must be cleaned after turning off Windows fast launch for the Windows
    AMI. Supported values include: snapshot."""

    SNAPSHOT = "snapshot"

    __str__ = str.__str__


ResourceTypeDisableFastLaunchResultOrStr: TypeAlias = Annotated[
    ResourceTypeDisableFastLaunchResult | str, open_enum_validator(ResourceTypeDisableFastLaunchResult)
]
