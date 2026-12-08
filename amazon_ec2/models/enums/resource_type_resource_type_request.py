from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeResourceTypeRequest(str, Enum):
    """The resource type."""

    EC2_INSTANCE = "ec2:Instance"
    EC2_LAUNCH_TEMPLATE = "ec2:LaunchTemplate"
    SSM_PARAMETER = "ssm:Parameter"
    IMAGEBUILDER_IMAGE_RECIPE = "imagebuilder:ImageRecipe"
    IMAGEBUILDER_CONTAINER_RECIPE = "imagebuilder:ContainerRecipe"

    __str__ = str.__str__


ResourceTypeResourceTypeRequestOrStr: TypeAlias = Annotated[
    ResourceTypeResourceTypeRequest | str, open_enum_validator(ResourceTypeResourceTypeRequest)
]
