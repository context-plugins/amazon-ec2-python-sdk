from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeVariantVfyixn(str, Enum):
    """The snapshot attribute to modify. Only volume creation permissions can be modified."""

    PRODUCT_CODES = "productCodes"
    CREATE_VOLUME_PERMISSION = "createVolumePermission"

    __str__ = str.__str__


AttributeVariantVfyixnOrStr: TypeAlias = Annotated[
    AttributeVariantVfyixn | str, open_enum_validator(AttributeVariantVfyixn)
]
