from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateInstanceMetadataOptionsResponse(str, Enum):
    """The state of the metadata option changes. pending - The metadata options are being updated and the instance is
    not ready to process metadata traffic with the new selection. applied - The metadata options have been successfully
    applied on the instance."""

    PENDING = "pending"
    APPLIED = "applied"

    __str__ = str.__str__


StateInstanceMetadataOptionsResponseOrStr: TypeAlias = Annotated[
    StateInstanceMetadataOptionsResponse | str, open_enum_validator(StateInstanceMetadataOptionsResponse)
]
