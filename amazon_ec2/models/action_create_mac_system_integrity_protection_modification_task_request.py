from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mac_system_integrity_protection_status import MacSystemIntegrityProtectionStatusOrStr
from .mac_system_integrity_protection_configuration_request import (
    MacSystemIntegrityProtectionConfigurationRequest,
    MacSystemIntegrityProtectionConfigurationRequestDict,
)
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateMacSystemIntegrityProtectionModificationTaskRequest(SdkBaseModel):
    action: Literal["CreateMacSystemIntegrityProtectionModificationTask"] = Field(
        default="CreateMacSystemIntegrityProtectionModificationTask", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring Idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the Amazon EC2 Mac instance."""

    mac_credentials: Optional[str] = Field(default=UNSET, alias="MacCredentials")
    """[Apple silicon Mac instances only] Specifies the following credentials: Internal disk administrative user
    Username - Only the default administrative user (aws-managed-user) is supported and it is used by default. You can't
    specify a different administrative user. Password - If you did not change the default password for aws-managed-user,
    specify the default password, which is blank. Otherwise, specify your password. Amazon EBS root volume
    administrative user Username - If you did not change the default administrative user, specify ec2-user. Otherwise,
    specify the username for your administrati"""

    mac_system_integrity_protection_configuration: Optional[MacSystemIntegrityProtectionConfigurationRequest] = Field(
        default=UNSET, alias="MacSystemIntegrityProtectionConfiguration"
    )
    mac_system_integrity_protection_status: MacSystemIntegrityProtectionStatusOrStr = Field(
        alias="MacSystemIntegrityProtectionStatus"
    )
    """Specifies the overall SIP status for the instance. To enable all SIP settings, specify enabled. To disable all
    SIP settings, specify disabled."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """Specifies tags to apply to the SIP modification task."""


class ActionCreateMacSystemIntegrityProtectionModificationTaskRequestDict(TypedDict):
    action: Literal["CreateMacSystemIntegrityProtectionModificationTask"]
    version: Literal["2016-11-15"]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    instance_id: str
    mac_credentials: NotRequired[str]
    mac_system_integrity_protection_configuration: NotRequired[MacSystemIntegrityProtectionConfigurationRequestDict]
    mac_system_integrity_protection_status: MacSystemIntegrityProtectionStatusOrStr
    tag_specifications: NotRequired[list[TagSpecificationDict]]
