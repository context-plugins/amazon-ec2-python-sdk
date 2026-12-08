from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeImageReference(str, Enum):
    """The type of resource referencing the image."""

    EC2_INSTANCE = "ec2:Instance"
    EC2_LAUNCH_TEMPLATE = "ec2:LaunchTemplate"
    SSM_PARAMETER = "ssm:Parameter"
    IMAGEBUILDER_IMAGE_RECIPE = "imagebuilder:ImageRecipe"
    IMAGEBUILDER_CONTAINER_RECIPE = "imagebuilder:ContainerRecipe"

    __str__ = str.__str__


ResourceTypeImageReferenceOrStr: TypeAlias = Annotated[
    ResourceTypeImageReference | str, open_enum_validator(ResourceTypeImageReference)
]
