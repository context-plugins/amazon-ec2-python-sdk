from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .modify_verified_access_endpoint_cidr_options import (
    ModifyVerifiedAccessEndpointCidrOptions,
    ModifyVerifiedAccessEndpointCidrOptionsDict,
)
from .modify_verified_access_endpoint_eni_options import (
    ModifyVerifiedAccessEndpointEniOptions,
    ModifyVerifiedAccessEndpointEniOptionsDict,
)
from .modify_verified_access_endpoint_load_balancer_options import (
    ModifyVerifiedAccessEndpointLoadBalancerOptions,
    ModifyVerifiedAccessEndpointLoadBalancerOptionsDict,
)
from .modify_verified_access_endpoint_rds_options import (
    ModifyVerifiedAccessEndpointRdsOptions,
    ModifyVerifiedAccessEndpointRdsOptionsDict,
)


class ModifyVerifiedAccessEndpointRequest(SdkBaseModel):
    verified_access_endpoint_id: str = Field(alias="VerifiedAccessEndpointId")
    """The ID of the Verified Access endpoint."""

    verified_access_group_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessGroupId")
    """The ID of the Verified Access group."""

    load_balancer_options: Optional[ModifyVerifiedAccessEndpointLoadBalancerOptions] = Field(
        default=UNSET, alias="LoadBalancerOptions"
    )
    network_interface_options: Optional[ModifyVerifiedAccessEndpointEniOptions] = Field(
        default=UNSET, alias="NetworkInterfaceOptions"
    )
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the Verified Access endpoint."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    rds_options: Optional[ModifyVerifiedAccessEndpointRdsOptions] = Field(default=UNSET, alias="RdsOptions")
    cidr_options: Optional[ModifyVerifiedAccessEndpointCidrOptions] = Field(default=UNSET, alias="CidrOptions")


class ModifyVerifiedAccessEndpointRequestDict(TypedDict):
    verified_access_endpoint_id: str
    verified_access_group_id: NotRequired[str]
    load_balancer_options: NotRequired[ModifyVerifiedAccessEndpointLoadBalancerOptionsDict]
    network_interface_options: NotRequired[ModifyVerifiedAccessEndpointEniOptionsDict]
    description: NotRequired[str]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
    rds_options: NotRequired[ModifyVerifiedAccessEndpointRdsOptionsDict]
    cidr_options: NotRequired[ModifyVerifiedAccessEndpointCidrOptionsDict]
