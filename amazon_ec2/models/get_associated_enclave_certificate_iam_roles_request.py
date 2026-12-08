from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAssociatedEnclaveCertificateIamRolesRequest(SdkBaseModel):
    certificate_arn: str = Field(alias="CertificateArn")
    """The ARN of the ACM certificate for which to view the associated IAM roles, encryption keys, and Amazon S3 object
    information."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class GetAssociatedEnclaveCertificateIamRolesRequestDict(TypedDict):
    certificate_arn: str
    dry_run: NotRequired[bool]
