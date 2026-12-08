from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_variant_nefrlf import AttributeVariantNefrlfOrStr
from .enums.operation_type import OperationTypeOrStr
from .load_permission_modifications import LoadPermissionModifications, LoadPermissionModificationsDict


class ActionModifyFpgaImageAttributeRequest(SdkBaseModel):
    action: Literal["ModifyFpgaImageAttribute"] = Field(default="ModifyFpgaImageAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    fpga_image_id: str = Field(alias="FpgaImageId")
    """The ID of the AFI."""

    attribute: Optional[AttributeVariantNefrlfOrStr] = Field(default=UNSET, alias="Attribute")
    """The name of the attribute."""

    operation_type: Optional[OperationTypeOrStr] = Field(default=UNSET, alias="OperationType")
    """The operation type."""

    user_ids: Optional[list[str]] = Field(default=UNSET, alias="UserIds")
    """The Amazon Web Services account IDs. This parameter is valid only when modifying the loadPermission attribute."""

    user_groups: Optional[list[str]] = Field(default=UNSET, alias="UserGroups")
    """The user groups. This parameter is valid only when modifying the loadPermission attribute."""

    product_codes: Optional[list[str]] = Field(default=UNSET, alias="ProductCodes")
    """The product codes. After you add a product code to an AFI, it can't be removed. This parameter is valid only when
    modifying the productCodes attribute."""

    load_permission: Optional[LoadPermissionModifications] = Field(default=UNSET, alias="LoadPermission")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the AFI."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A name for the AFI."""


class ActionModifyFpgaImageAttributeRequestDict(TypedDict):
    action: Literal["ModifyFpgaImageAttribute"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    fpga_image_id: str
    attribute: NotRequired[AttributeVariantNefrlfOrStr]
    operation_type: NotRequired[OperationTypeOrStr]
    user_ids: NotRequired[list[str]]
    user_groups: NotRequired[list[str]]
    product_codes: NotRequired[list[str]]
    load_permission: NotRequired[LoadPermissionModificationsDict]
    description: NotRequired[str]
    name: NotRequired[str]
