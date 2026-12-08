from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateEnclaveCertificateIamRoleRequest(SdkBaseModel):
    action: Literal["AssociateEnclaveCertificateIamRole"] = Field(
        default="AssociateEnclaveCertificateIamRole", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    certificate_arn: str = Field(alias="CertificateArn")
    """The ARN of the ACM certificate with which to associate the IAM role."""

    role_arn: str = Field(alias="RoleArn")
    """The ARN of the IAM role to associate with the ACM certificate. You can associate up to 16 IAM roles with an ACM
    certificate."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAssociateEnclaveCertificateIamRoleRequestDict(TypedDict):
    action: Literal["AssociateEnclaveCertificateIamRole"]
    version: Literal["2016-11-15"]
    certificate_arn: str
    role_arn: str
    dry_run: NotRequired[bool]
