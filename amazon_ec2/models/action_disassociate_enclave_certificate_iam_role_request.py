from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisassociateEnclaveCertificateIamRoleRequest(SdkBaseModel):
    action: Literal["DisassociateEnclaveCertificateIamRole"] = Field(
        default="DisassociateEnclaveCertificateIamRole", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    certificate_arn: str = Field(alias="CertificateArn")
    """The ARN of the ACM certificate from which to disassociate the IAM role."""

    role_arn: str = Field(alias="RoleArn")
    """The ARN of the IAM role to disassociate."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDisassociateEnclaveCertificateIamRoleRequestDict(TypedDict):
    action: Literal["DisassociateEnclaveCertificateIamRole"]
    version: Literal["2016-11-15"]
    certificate_arn: str
    role_arn: str
    dry_run: NotRequired[bool]
