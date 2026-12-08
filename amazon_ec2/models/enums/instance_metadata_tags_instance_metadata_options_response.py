from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceMetadataTagsInstanceMetadataOptionsResponse(str, Enum):
    """Indicates whether access to instance tags from the instance metadata is enabled or disabled. For more
    information, see View tags for your EC2 instances using instance metadata."""

    DISABLED = "disabled"
    ENABLED = "enabled"

    __str__ = str.__str__


InstanceMetadataTagsInstanceMetadataOptionsResponseOrStr: TypeAlias = Annotated[
    InstanceMetadataTagsInstanceMetadataOptionsResponse | str,
    open_enum_validator(InstanceMetadataTagsInstanceMetadataOptionsResponse),
]
