from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_boolean_value import AttributeBooleanValue, AttributeBooleanValueDict
from .attribute_value import AttributeValue, AttributeValueDict
from .enclave_options_request import EnclaveOptionsRequest, EnclaveOptionsRequestDict
from .enums.attribute_variant_jpnznk import AttributeVariantJpnznkOrStr
from .instance_block_device_mapping_specification import (
    InstanceBlockDeviceMappingSpecification,
    InstanceBlockDeviceMappingSpecificationDict,
)
from .secure_blob_attribute_value import SecureBlobAttributeValue, SecureBlobAttributeValueDict


class ActionModifyInstanceAttributeRequest(SdkBaseModel):
    action: Literal["ModifyInstanceAttribute"] = Field(default="ModifyInstanceAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    source_dest_check: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="SourceDestCheck")
    enclave_options: Optional[EnclaveOptionsRequest] = Field(default=UNSET, alias="EnclaveOptions")
    disable_api_stop: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="DisableApiStop")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    attribute: Optional[AttributeVariantJpnznkOrStr] = Field(default=UNSET, alias="Attribute")
    """The name of the attribute to modify. When changing the instance type: If the original instance type is configured
    for configurable bandwidth, and the desired instance type doesn't support configurable bandwidth, first set the
    existing bandwidth configuration to default using the ModifyInstanceNetworkPerformanceOptions operation. You can
    modify the following attributes only: disableApiTermination | instanceType | kernel | ramdisk |
    instanceInitiatedShutdownBehavior | blockDeviceMapping | userData | sourceDestCheck | groupSet | ebsOptimized |
    sriovNetSupport | enaSupport | nvmeSupport | disableA"""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """A new value for the attribute. Use only with the kernel, ramdisk, userData, disableApiTermination, or
    instanceInitiatedShutdownBehavior attribute."""

    block_device_mappings: Optional[list[InstanceBlockDeviceMappingSpecification]] = Field(
        default=UNSET, alias="BlockDeviceMappings"
    )
    """Modifies the DeleteOnTermination attribute for volumes that are currently attached. The volume must be owned by
    the caller. If no value is specified for DeleteOnTermination, the default is true and the volume is deleted when the
    instance is terminated. You can't modify the DeleteOnTermination attribute for volumes that are attached to Amazon
    Web Services-managed resources. To add instance store volumes to an Amazon EBS-backed instance, you must add them
    when you launch the instance. For more information, see Update the block device mapping when launching an instance
    in the Amazon EC2 User Guid"""

    disable_api_termination: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="DisableApiTermination")
    instance_type: Optional[AttributeValue] = Field(default=UNSET, alias="InstanceType")
    kernel: Optional[AttributeValue] = Field(default=UNSET, alias="Kernel")
    ramdisk: Optional[AttributeValue] = Field(default=UNSET, alias="Ramdisk")
    user_data: Optional[SecureBlobAttributeValue] = Field(default=UNSET, alias="UserData")
    instance_initiated_shutdown_behavior: Optional[AttributeValue] = Field(
        default=UNSET, alias="InstanceInitiatedShutdownBehavior"
    )
    groups: Optional[list[str]] = Field(default=UNSET, alias="Groups")
    """Replaces the security groups of the instance with the specified security groups. You must specify the ID of at
    least one security group, even if it's just the default security group for the VPC."""

    ebs_optimized: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="EbsOptimized")
    sriov_net_support: Optional[AttributeValue] = Field(default=UNSET, alias="SriovNetSupport")
    ena_support: Optional[AttributeBooleanValue] = Field(default=UNSET, alias="EnaSupport")


class ActionModifyInstanceAttributeRequestDict(TypedDict):
    action: Literal["ModifyInstanceAttribute"]
    version: Literal["2016-11-15"]
    source_dest_check: NotRequired[AttributeBooleanValueDict]
    enclave_options: NotRequired[EnclaveOptionsRequestDict]
    disable_api_stop: NotRequired[AttributeBooleanValueDict]
    dry_run: NotRequired[bool]
    instance_id: str
    attribute: NotRequired[AttributeVariantJpnznkOrStr]
    value: NotRequired[str]
    block_device_mappings: NotRequired[list[InstanceBlockDeviceMappingSpecificationDict]]
    disable_api_termination: NotRequired[AttributeBooleanValueDict]
    instance_type: NotRequired[AttributeValueDict]
    kernel: NotRequired[AttributeValueDict]
    ramdisk: NotRequired[AttributeValueDict]
    user_data: NotRequired[SecureBlobAttributeValueDict]
    instance_initiated_shutdown_behavior: NotRequired[AttributeValueDict]
    groups: NotRequired[list[str]]
    ebs_optimized: NotRequired[AttributeBooleanValueDict]
    sriov_net_support: NotRequired[AttributeValueDict]
    ena_support: NotRequired[AttributeBooleanValueDict]
