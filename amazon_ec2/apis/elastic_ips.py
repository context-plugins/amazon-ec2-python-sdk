from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..models.action_allocate_address_request import ActionAllocateAddressRequest, ActionAllocateAddressRequestDict
from ..models.action_associate_address_request import ActionAssociateAddressRequest, ActionAssociateAddressRequestDict
from ..models.action_release_address_request import ActionReleaseAddressRequest, ActionReleaseAddressRequestDict
from ..server.server import Server


class ElasticIps:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ElasticIpsWithRawResponse(client, server, auth)

    def allocate_address(
        self,
        body: ActionAllocateAddressRequest | ActionAllocateAddressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Allocates an Elastic IP address to your Amazon Web Services account. After you allocate the Elastic IP
        address you can associate it with an instance or network interface. After you release an Elastic IP address, it
        is released to the IP address pool and can be allocated to a different Amazon Web Services account. You can
        allocate an Elastic IP address from one of the following address pools: Amazon's pool of IPv4 addresses Public
        IPv4 address range that you own and bring to your Amazon Web Services account using Bring Your Own IP Addresses
        (BYOIP) An IPv4 IPAM pool with an Amazon-provided or BYOIP public IPv4 address range IPv4 addresses from your
        on-premises network made available for use with an Outpost using a customer-owned IP address pool (CoIP pool)
        For more information, see Elastic IP Addresses in the Amazon EC2 User Guide. If you release an Elastic IP
        address, you might be able to recover it. You cannot recover an Elastic IP address that you released after it is
        allocated to another Amazon Web Services account. To attempt to recover an Elastic IP address that you released,
        specify it in this operation. You can allocate a carrier IP address which is a public IP address from

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.allocate_address(body, request_options=request_options))

    def associate_address(
        self,
        body: ActionAssociateAddressRequest | ActionAssociateAddressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates an Elastic IP address, or carrier IP address (for instances that are in subnets in Wavelength
        Zones) with an instance or a network interface. Before you can use an Elastic IP address, you must allocate it
        to your account. If the Elastic IP address is already associated with a different instance, it is disassociated
        from that instance and associated with the specified instance. If you associate an Elastic IP address with an
        instance that has an existing Elastic IP address, the existing address is disassociated from the instance, but
        remains allocated to your account. [Subnets in Wavelength Zones] You can associate an IP address from the
        telecommunication carrier to the instance or network interface. You cannot associate an Elastic IP address with
        an interface in a different network border group. This is an idempotent operation. If you perform the operation
        more than once, Amazon EC2 doesn't return an error, and you may be charged for each time the Elastic IP address
        is remapped to the same instance. For more information, see the Elastic IP Addresses section of Amazon EC2
        Pricing.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_address(body, request_options=request_options))

    def release_address(
        self,
        body: ActionReleaseAddressRequest | ActionReleaseAddressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Releases the specified Elastic IP address. [Default VPC] Releasing an Elastic IP address automatically
        disassociates it from any instance that it's associated with. Alternatively, you can disassociate an Elastic IP
        address without releasing it. [Nondefault VPC] You must disassociate the Elastic IP address before you can
        release it. Otherwise, Amazon EC2 returns an error (InvalidIPAddress.InUse). After releasing an Elastic IP
        address, it is released to the IP address pool. Be sure to update your DNS records and any servers or devices
        that communicate with the address. If you attempt to release an Elastic IP address that you already released,
        you'll get an AuthFailure error if the address is already allocated to another Amazon Web Services account.
        After you release an Elastic IP address, you might be able to recover it. For more information, see Release an
        Elastic IP address.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.release_address(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ElasticIpsWithRawResponse:
        return self._with_raw_response


class AsyncElasticIps:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncElasticIpsWithRawResponse(client, server, auth)

    async def allocate_address(
        self,
        body: ActionAllocateAddressRequest | ActionAllocateAddressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Allocates an Elastic IP address to your Amazon Web Services account. After you allocate the Elastic IP
        address you can associate it with an instance or network interface. After you release an Elastic IP address, it
        is released to the IP address pool and can be allocated to a different Amazon Web Services account. You can
        allocate an Elastic IP address from one of the following address pools: Amazon's pool of IPv4 addresses Public
        IPv4 address range that you own and bring to your Amazon Web Services account using Bring Your Own IP Addresses
        (BYOIP) An IPv4 IPAM pool with an Amazon-provided or BYOIP public IPv4 address range IPv4 addresses from your
        on-premises network made available for use with an Outpost using a customer-owned IP address pool (CoIP pool)
        For more information, see Elastic IP Addresses in the Amazon EC2 User Guide. If you release an Elastic IP
        address, you might be able to recover it. You cannot recover an Elastic IP address that you released after it is
        allocated to another Amazon Web Services account. To attempt to recover an Elastic IP address that you released,
        specify it in this operation. You can allocate a carrier IP address which is a public IP address from

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.allocate_address(body, request_options=request_options))

    async def associate_address(
        self,
        body: ActionAssociateAddressRequest | ActionAssociateAddressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates an Elastic IP address, or carrier IP address (for instances that are in subnets in Wavelength
        Zones) with an instance or a network interface. Before you can use an Elastic IP address, you must allocate it
        to your account. If the Elastic IP address is already associated with a different instance, it is disassociated
        from that instance and associated with the specified instance. If you associate an Elastic IP address with an
        instance that has an existing Elastic IP address, the existing address is disassociated from the instance, but
        remains allocated to your account. [Subnets in Wavelength Zones] You can associate an IP address from the
        telecommunication carrier to the instance or network interface. You cannot associate an Elastic IP address with
        an interface in a different network border group. This is an idempotent operation. If you perform the operation
        more than once, Amazon EC2 doesn't return an error, and you may be charged for each time the Elastic IP address
        is remapped to the same instance. For more information, see the Elastic IP Addresses section of Amazon EC2
        Pricing.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.associate_address(body, request_options=request_options))

    async def release_address(
        self,
        body: ActionReleaseAddressRequest | ActionReleaseAddressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Releases the specified Elastic IP address. [Default VPC] Releasing an Elastic IP address automatically
        disassociates it from any instance that it's associated with. Alternatively, you can disassociate an Elastic IP
        address without releasing it. [Nondefault VPC] You must disassociate the Elastic IP address before you can
        release it. Otherwise, Amazon EC2 returns an error (InvalidIPAddress.InUse). After releasing an Elastic IP
        address, it is released to the IP address pool. Be sure to update your DNS records and any servers or devices
        that communicate with the address. If you attempt to release an Elastic IP address that you already released,
        you'll get an AuthFailure error if the address is already allocated to another Amazon Web Services account.
        After you release an Elastic IP address, you might be able to recover it. For more information, see Release an
        Elastic IP address.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.release_address(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncElasticIpsWithRawResponse:
        return self._with_raw_response


class ElasticIpsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def allocate_address(
        self,
        body: ActionAllocateAddressRequest | ActionAllocateAddressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Allocates an Elastic IP address to your Amazon Web Services account. After you allocate the Elastic IP
        address you can associate it with an instance or network interface. After you release an Elastic IP address, it
        is released to the IP address pool and can be allocated to a different Amazon Web Services account. You can
        allocate an Elastic IP address from one of the following address pools: Amazon's pool of IPv4 addresses Public
        IPv4 address range that you own and bring to your Amazon Web Services account using Bring Your Own IP Addresses
        (BYOIP) An IPv4 IPAM pool with an Amazon-provided or BYOIP public IPv4 address range IPv4 addresses from your
        on-premises network made available for use with an Outpost using a customer-owned IP address pool (CoIP pool)
        For more information, see Elastic IP Addresses in the Amazon EC2 User Guide. If you release an Elastic IP
        address, you might be able to recover it. You cannot recover an Elastic IP address that you released after it is
        allocated to another Amazon Web Services account. To attempt to recover an Elastic IP address that you released,
        specify it in this operation. You can allocate a carrier IP address which is a public IP address from

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AllocateAddress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAllocateAddressRequest | ActionAllocateAddressRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def associate_address(
        self,
        body: ActionAssociateAddressRequest | ActionAssociateAddressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates an Elastic IP address, or carrier IP address (for instances that are in subnets in Wavelength
        Zones) with an instance or a network interface. Before you can use an Elastic IP address, you must allocate it
        to your account. If the Elastic IP address is already associated with a different instance, it is disassociated
        from that instance and associated with the specified instance. If you associate an Elastic IP address with an
        instance that has an existing Elastic IP address, the existing address is disassociated from the instance, but
        remains allocated to your account. [Subnets in Wavelength Zones] You can associate an IP address from the
        telecommunication carrier to the instance or network interface. You cannot associate an Elastic IP address with
        an interface in a different network border group. This is an idempotent operation. If you perform the operation
        more than once, Amazon EC2 doesn't return an error, and you may be charged for each time the Elastic IP address
        is remapped to the same instance. For more information, see the Elastic IP Addresses section of Amazon EC2
        Pricing.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateAddress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAssociateAddressRequest | ActionAssociateAddressRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def release_address(
        self,
        body: ActionReleaseAddressRequest | ActionReleaseAddressRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Releases the specified Elastic IP address. [Default VPC] Releasing an Elastic IP address automatically
        disassociates it from any instance that it's associated with. Alternatively, you can disassociate an Elastic IP
        address without releasing it. [Nondefault VPC] You must disassociate the Elastic IP address before you can
        release it. Otherwise, Amazon EC2 returns an error (InvalidIPAddress.InUse). After releasing an Elastic IP
        address, it is released to the IP address pool. Be sure to update your DNS records and any servers or devices
        that communicate with the address. If you attempt to release an Elastic IP address that you already released,
        you'll get an AuthFailure error if the address is already allocated to another Amazon Web Services account.
        After you release an Elastic IP address, you might be able to recover it. For more information, see Release an
        Elastic IP address.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ReleaseAddress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionReleaseAddressRequest | ActionReleaseAddressRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncElasticIpsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def allocate_address(
        self,
        body: ActionAllocateAddressRequest | ActionAllocateAddressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Allocates an Elastic IP address to your Amazon Web Services account. After you allocate the Elastic IP
        address you can associate it with an instance or network interface. After you release an Elastic IP address, it
        is released to the IP address pool and can be allocated to a different Amazon Web Services account. You can
        allocate an Elastic IP address from one of the following address pools: Amazon's pool of IPv4 addresses Public
        IPv4 address range that you own and bring to your Amazon Web Services account using Bring Your Own IP Addresses
        (BYOIP) An IPv4 IPAM pool with an Amazon-provided or BYOIP public IPv4 address range IPv4 addresses from your
        on-premises network made available for use with an Outpost using a customer-owned IP address pool (CoIP pool)
        For more information, see Elastic IP Addresses in the Amazon EC2 User Guide. If you release an Elastic IP
        address, you might be able to recover it. You cannot recover an Elastic IP address that you released after it is
        allocated to another Amazon Web Services account. To attempt to recover an Elastic IP address that you released,
        specify it in this operation. You can allocate a carrier IP address which is a public IP address from

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AllocateAddress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAllocateAddressRequest | ActionAllocateAddressRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def associate_address(
        self,
        body: ActionAssociateAddressRequest | ActionAssociateAddressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates an Elastic IP address, or carrier IP address (for instances that are in subnets in Wavelength
        Zones) with an instance or a network interface. Before you can use an Elastic IP address, you must allocate it
        to your account. If the Elastic IP address is already associated with a different instance, it is disassociated
        from that instance and associated with the specified instance. If you associate an Elastic IP address with an
        instance that has an existing Elastic IP address, the existing address is disassociated from the instance, but
        remains allocated to your account. [Subnets in Wavelength Zones] You can associate an IP address from the
        telecommunication carrier to the instance or network interface. You cannot associate an Elastic IP address with
        an interface in a different network border group. This is an idempotent operation. If you perform the operation
        more than once, Amazon EC2 doesn't return an error, and you may be charged for each time the Elastic IP address
        is remapped to the same instance. For more information, see the Elastic IP Addresses section of Amazon EC2
        Pricing.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateAddress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionAssociateAddressRequest | ActionAssociateAddressRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def release_address(
        self,
        body: ActionReleaseAddressRequest | ActionReleaseAddressRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Releases the specified Elastic IP address. [Default VPC] Releasing an Elastic IP address automatically
        disassociates it from any instance that it's associated with. Alternatively, you can disassociate an Elastic IP
        address without releasing it. [Nondefault VPC] You must disassociate the Elastic IP address before you can
        release it. Otherwise, Amazon EC2 returns an error (InvalidIPAddress.InUse). After releasing an Elastic IP
        address, it is released to the IP address pool. Be sure to update your DNS records and any servers or devices
        that communicate with the address. If you attempt to release an Elastic IP address that you already released,
        you'll get an AuthFailure error if the address is already allocated to another Amazon Web Services account.
        After you release an Elastic IP address, you might be able to recover it. For more information, see Release an
        Elastic IP address.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ReleaseAddress"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionReleaseAddressRequest | ActionReleaseAddressRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
