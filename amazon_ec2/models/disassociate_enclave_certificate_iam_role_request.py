from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateEnclaveCertificateIamRoleRequest(SdkBaseModel):
    certificate_arn: str = Field(alias="CertificateArn")
    """The ARN of the ACM certificate from which to disassociate the IAM role."""

    role_arn: str = Field(alias="RoleArn")
    """The ARN of the IAM role to disassociate."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DisassociateEnclaveCertificateIamRoleRequestDict(TypedDict):
    certificate_arn: str
    role_arn: str
    dry_run: NotRequired[bool]
