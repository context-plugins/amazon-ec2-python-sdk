from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.product_code_type import ProductCodeTypeOrStr


class ProductCode(SdkBaseModel):
    product_code_id: Optional[str] = Field(default=UNSET, alias="ProductCodeId")
    """The product code."""

    product_code_type: Optional[ProductCodeTypeOrStr] = Field(default=UNSET, alias="ProductCodeType")
    """The type of product code."""


class ProductCodeDict(TypedDict):
    product_code_id: NotRequired[str]
    product_code_type: NotRequired[ProductCodeTypeOrStr]
