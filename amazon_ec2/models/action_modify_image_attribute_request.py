from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_value import AttributeValue, AttributeValueDict
from .enums.operation_type_amazon_elastic_compute_cloud_image_attribute_api import (
    OperationTypeAmazonElasticComputeCloudImageAttributeApiOrStr,
)
from .launch_permission_modifications import LaunchPermissionModifications, LaunchPermissionModificationsDict


class ActionModifyImageAttributeRequest(SdkBaseModel):
    action: Literal["ModifyImageAttribute"] = Field(default="ModifyImageAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    attribute: Optional[str] = Field(default=UNSET, alias="Attribute")
    """The name of the attribute to modify. Valid values: description | imdsSupport | launchPermission"""

    description: Optional[AttributeValue] = Field(default=UNSET, alias="Description")
    image_id: str = Field(alias="ImageId")
    """The ID of the AMI."""

    launch_permission: Optional[LaunchPermissionModifications] = Field(default=UNSET, alias="LaunchPermission")
    operation_type: Optional[OperationTypeAmazonElasticComputeCloudImageAttributeApiOrStr] = Field(
        default=UNSET, alias="OperationType"
    )
    """The operation type. This parameter can be used only when the Attribute parameter is launchPermission."""

    product_codes: Optional[list[str]] = Field(default=UNSET, alias="ProductCodes")
    """Not supported."""

    user_groups: Optional[list[str]] = Field(default=UNSET, alias="UserGroups")
    """The user groups. This parameter can be used only when the Attribute parameter is launchPermission."""

    user_ids: Optional[list[str]] = Field(default=UNSET, alias="UserIds")
    """The Amazon Web Services account IDs. This parameter can be used only when the Attribute parameter is
    launchPermission."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the attribute being modified. This parameter can be used only when the Attribute parameter is
    description or imdsSupport."""

    organization_arns: Optional[list[str]] = Field(default=UNSET, alias="OrganizationArns")
    """The Amazon Resource Name (ARN) of an organization. This parameter can be used only when the Attribute parameter
    is launchPermission."""

    organizational_unit_arns: Optional[list[str]] = Field(default=UNSET, alias="OrganizationalUnitArns")
    """The Amazon Resource Name (ARN) of an organizational unit (OU). This parameter can be used only when the Attribute
    parameter is launchPermission."""

    imds_support: Optional[AttributeValue] = Field(default=UNSET, alias="ImdsSupport")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyImageAttributeRequestDict(TypedDict):
    action: Literal["ModifyImageAttribute"]
    version: Literal["2016-11-15"]
    attribute: NotRequired[str]
    description: NotRequired[AttributeValueDict]
    image_id: str
    launch_permission: NotRequired[LaunchPermissionModificationsDict]
    operation_type: NotRequired[OperationTypeAmazonElasticComputeCloudImageAttributeApiOrStr]
    product_codes: NotRequired[list[str]]
    user_groups: NotRequired[list[str]]
    user_ids: NotRequired[list[str]]
    value: NotRequired[str]
    organization_arns: NotRequired[list[str]]
    organizational_unit_arns: NotRequired[list[str]]
    imds_support: NotRequired[AttributeValueDict]
    dry_run: NotRequired[bool]
