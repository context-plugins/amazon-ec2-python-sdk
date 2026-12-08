from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttachmentType(str, Enum):
    """The type of attachment used to provide connectivity between the Amazon Web Services Verified Access endpoint and
    the application."""

    VPC = "vpc"

    __str__ = str.__str__


AttachmentTypeOrStr: TypeAlias = Annotated[AttachmentType | str, open_enum_validator(AttachmentType)]
