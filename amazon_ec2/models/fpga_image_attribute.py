from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .load_permission import LoadPermission, LoadPermissionDict
from .product_code import ProductCode, ProductCodeDict


class FpgaImageAttribute(SdkBaseModel):
    fpga_image_id: Optional[str] = Field(default=UNSET, alias="FpgaImageId")
    """The ID of the AFI."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the AFI."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the AFI."""

    load_permissions: Optional[list[LoadPermission]] = Field(default=UNSET, alias="LoadPermissions")
    """The load permissions."""

    product_codes: Optional[list[ProductCode]] = Field(default=UNSET, alias="ProductCodes")
    """The product codes."""


class FpgaImageAttributeDict(TypedDict):
    fpga_image_id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    load_permissions: NotRequired[list[LoadPermissionDict]]
    product_codes: NotRequired[list[ProductCodeDict]]
