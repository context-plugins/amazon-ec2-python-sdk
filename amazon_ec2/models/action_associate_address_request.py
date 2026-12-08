from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateAddressRequest(SdkBaseModel):
    action: Literal["AssociateAddress"] = Field(default="AssociateAddress", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    allocation_id: Optional[str] = Field(default=UNSET, alias="AllocationId")
    """The allocation ID. This is required."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance. The instance must have exactly one attached network interface. You can specify either the
    instance ID or the network interface ID, but not both."""

    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """Deprecated."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface. If the instance has more than one network interface, you must specify a network
    interface ID. You can specify either the instance ID or the network interface ID, but not both."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The primary or secondary private IP address to associate with the Elastic IP address. If no private IP address is
    specified, the Elastic IP address is associated with the primary private IP address."""

    allow_reassociation: Optional[bool] = Field(default=UNSET, alias="AllowReassociation")
    """Reassociation is automatic, but you can specify false to ensure the operation fails if the Elastic IP address is
    already associated with another resource."""


class ActionAssociateAddressRequestDict(TypedDict):
    action: Literal["AssociateAddress"]
    version: Literal["2016-11-15"]
    allocation_id: NotRequired[str]
    instance_id: NotRequired[str]
    public_ip: NotRequired[str]
    dry_run: NotRequired[bool]
    network_interface_id: NotRequired[str]
    private_ip_address: NotRequired[str]
    allow_reassociation: NotRequired[bool]
