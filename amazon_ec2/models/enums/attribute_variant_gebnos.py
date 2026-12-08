from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeVariantGebnos(str, Enum):
    """The attribute to reset. Currently, only the attribute for permission to create volumes can be reset."""

    PRODUCT_CODES = "productCodes"
    CREATE_VOLUME_PERMISSION = "createVolumePermission"

    __str__ = str.__str__


AttributeVariantGebnosOrStr: TypeAlias = Annotated[
    AttributeVariantGebnos | str, open_enum_validator(AttributeVariantGebnos)
]
