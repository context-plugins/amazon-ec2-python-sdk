from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_credit_specification_request import (
    InstanceCreditSpecificationRequest,
    InstanceCreditSpecificationRequestDict,
)


class ModifyInstanceCreditSpecificationRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more
    information, see Ensuring Idempotency."""

    instance_credit_specifications: list[InstanceCreditSpecificationRequest] = Field(
        alias="InstanceCreditSpecifications"
    )
    """Information about the credit option for CPU usage."""


class ModifyInstanceCreditSpecificationRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
    instance_credit_specifications: list[InstanceCreditSpecificationRequestDict]
