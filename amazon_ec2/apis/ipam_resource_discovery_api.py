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
from ..models.action_associate_ipam_resource_discovery_request import (
    ActionAssociateIpamResourceDiscoveryRequest,
    ActionAssociateIpamResourceDiscoveryRequestDict,
)
from ..models.action_create_ipam_resource_discovery_request import (
    ActionCreateIpamResourceDiscoveryRequest,
    ActionCreateIpamResourceDiscoveryRequestDict,
)
from ..models.action_delete_ipam_resource_discovery_request import (
    ActionDeleteIpamResourceDiscoveryRequest,
    ActionDeleteIpamResourceDiscoveryRequestDict,
)
from ..models.action_describe_ipam_resource_discoveries_request import (
    ActionDescribeIpamResourceDiscoveriesRequest,
    ActionDescribeIpamResourceDiscoveriesRequestDict,
)
from ..models.action_disassociate_ipam_resource_discovery_request import (
    ActionDisassociateIpamResourceDiscoveryRequest,
    ActionDisassociateIpamResourceDiscoveryRequestDict,
)
from ..models.action_modify_ipam_resource_discovery_request import (
    ActionModifyIpamResourceDiscoveryRequest,
    ActionModifyIpamResourceDiscoveryRequestDict,
)
from ..server.server import Server


class IpamResourceDiscoveryApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IpamResourceDiscoveryApiWithRawResponse(client, server, auth)

    def associate_ipam_resource_discovery(
        self,
        body: ActionAssociateIpamResourceDiscoveryRequest | ActionAssociateIpamResourceDiscoveryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates an IPAM resource discovery with an Amazon VPC IPAM. A resource discovery is an IPAM component that
        enables IPAM to manage and monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_ipam_resource_discovery(body, request_options=request_options))

    def create_ipam_resource_discovery(
        self,
        body: ActionCreateIpamResourceDiscoveryRequest | ActionCreateIpamResourceDiscoveryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IPAM resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and
        monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_ipam_resource_discovery(body, request_options=request_options))

    def delete_ipam_resource_discovery(
        self,
        body: ActionDeleteIpamResourceDiscoveryRequest | ActionDeleteIpamResourceDiscoveryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an IPAM resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and
        monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_ipam_resource_discovery(body, request_options=request_options))

    def describe_ipam_resource_discoveries(
        self,
        body: ActionDescribeIpamResourceDiscoveriesRequest | ActionDescribeIpamResourceDiscoveriesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes IPAM resource discoveries. A resource discovery is an IPAM component that enables IPAM to manage
        and monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_ipam_resource_discoveries(body, request_options=request_options))

    def disassociate_ipam_resource_discovery(
        self,
        body: ActionDisassociateIpamResourceDiscoveryRequest | ActionDisassociateIpamResourceDiscoveryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a resource discovery from an Amazon VPC IPAM. A resource discovery is an IPAM component that
        enables IPAM to manage and monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_ipam_resource_discovery(body, request_options=request_options)
        )

    def modify_ipam_resource_discovery(
        self,
        body: ActionModifyIpamResourceDiscoveryRequest | ActionModifyIpamResourceDiscoveryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and
        monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_ipam_resource_discovery(body, request_options=request_options))

    @property
    def with_raw_response(self) -> IpamResourceDiscoveryApiWithRawResponse:
        return self._with_raw_response


class AsyncIpamResourceDiscoveryApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIpamResourceDiscoveryApiWithRawResponse(client, server, auth)

    async def associate_ipam_resource_discovery(
        self,
        body: ActionAssociateIpamResourceDiscoveryRequest | ActionAssociateIpamResourceDiscoveryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates an IPAM resource discovery with an Amazon VPC IPAM. A resource discovery is an IPAM component that
        enables IPAM to manage and monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_ipam_resource_discovery(body, request_options=request_options)
        )

    async def create_ipam_resource_discovery(
        self,
        body: ActionCreateIpamResourceDiscoveryRequest | ActionCreateIpamResourceDiscoveryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an IPAM resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and
        monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_ipam_resource_discovery(body, request_options=request_options)
        )

    async def delete_ipam_resource_discovery(
        self,
        body: ActionDeleteIpamResourceDiscoveryRequest | ActionDeleteIpamResourceDiscoveryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an IPAM resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and
        monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_ipam_resource_discovery(body, request_options=request_options)
        )

    async def describe_ipam_resource_discoveries(
        self,
        body: ActionDescribeIpamResourceDiscoveriesRequest | ActionDescribeIpamResourceDiscoveriesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes IPAM resource discoveries. A resource discovery is an IPAM component that enables IPAM to manage
        and monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_ipam_resource_discoveries(body, request_options=request_options)
        )

    async def disassociate_ipam_resource_discovery(
        self,
        body: ActionDisassociateIpamResourceDiscoveryRequest | ActionDisassociateIpamResourceDiscoveryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disassociates a resource discovery from an Amazon VPC IPAM. A resource discovery is an IPAM component that
        enables IPAM to manage and monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_ipam_resource_discovery(body, request_options=request_options)
        )

    async def modify_ipam_resource_discovery(
        self,
        body: ActionModifyIpamResourceDiscoveryRequest | ActionModifyIpamResourceDiscoveryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies a resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and
        monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_ipam_resource_discovery(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncIpamResourceDiscoveryApiWithRawResponse:
        return self._with_raw_response


class IpamResourceDiscoveryApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_ipam_resource_discovery(
        self,
        body: ActionAssociateIpamResourceDiscoveryRequest | ActionAssociateIpamResourceDiscoveryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates an IPAM resource discovery with an Amazon VPC IPAM. A resource discovery is an IPAM component that
        enables IPAM to manage and monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateIpamResourceDiscovery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateIpamResourceDiscoveryRequest | ActionAssociateIpamResourceDiscoveryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_ipam_resource_discovery(
        self,
        body: ActionCreateIpamResourceDiscoveryRequest | ActionCreateIpamResourceDiscoveryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an IPAM resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and
        monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamResourceDiscovery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateIpamResourceDiscoveryRequest | ActionCreateIpamResourceDiscoveryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_ipam_resource_discovery(
        self,
        body: ActionDeleteIpamResourceDiscoveryRequest | ActionDeleteIpamResourceDiscoveryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an IPAM resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and
        monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamResourceDiscovery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteIpamResourceDiscoveryRequest | ActionDeleteIpamResourceDiscoveryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_ipam_resource_discoveries(
        self,
        body: ActionDescribeIpamResourceDiscoveriesRequest | ActionDescribeIpamResourceDiscoveriesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes IPAM resource discoveries. A resource discovery is an IPAM component that enables IPAM to manage
        and monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamResourceDiscoveries"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeIpamResourceDiscoveriesRequest | ActionDescribeIpamResourceDiscoveriesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def disassociate_ipam_resource_discovery(
        self,
        body: ActionDisassociateIpamResourceDiscoveryRequest | ActionDisassociateIpamResourceDiscoveryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates a resource discovery from an Amazon VPC IPAM. A resource discovery is an IPAM component that
        enables IPAM to manage and monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateIpamResourceDiscovery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDisassociateIpamResourceDiscoveryRequest | ActionDisassociateIpamResourceDiscoveryRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_ipam_resource_discovery(
        self,
        body: ActionModifyIpamResourceDiscoveryRequest | ActionModifyIpamResourceDiscoveryRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and
        monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamResourceDiscovery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyIpamResourceDiscoveryRequest | ActionModifyIpamResourceDiscoveryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncIpamResourceDiscoveryApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_ipam_resource_discovery(
        self,
        body: ActionAssociateIpamResourceDiscoveryRequest | ActionAssociateIpamResourceDiscoveryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates an IPAM resource discovery with an Amazon VPC IPAM. A resource discovery is an IPAM component that
        enables IPAM to manage and monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateIpamResourceDiscovery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateIpamResourceDiscoveryRequest | ActionAssociateIpamResourceDiscoveryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_ipam_resource_discovery(
        self,
        body: ActionCreateIpamResourceDiscoveryRequest | ActionCreateIpamResourceDiscoveryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an IPAM resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and
        monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateIpamResourceDiscovery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionCreateIpamResourceDiscoveryRequest | ActionCreateIpamResourceDiscoveryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_ipam_resource_discovery(
        self,
        body: ActionDeleteIpamResourceDiscoveryRequest | ActionDeleteIpamResourceDiscoveryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes an IPAM resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and
        monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteIpamResourceDiscovery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDeleteIpamResourceDiscoveryRequest | ActionDeleteIpamResourceDiscoveryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_ipam_resource_discoveries(
        self,
        body: ActionDescribeIpamResourceDiscoveriesRequest | ActionDescribeIpamResourceDiscoveriesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes IPAM resource discoveries. A resource discovery is an IPAM component that enables IPAM to manage
        and monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeIpamResourceDiscoveries"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeIpamResourceDiscoveriesRequest | ActionDescribeIpamResourceDiscoveriesRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def disassociate_ipam_resource_discovery(
        self,
        body: ActionDisassociateIpamResourceDiscoveryRequest | ActionDisassociateIpamResourceDiscoveryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disassociates a resource discovery from an Amazon VPC IPAM. A resource discovery is an IPAM component that
        enables IPAM to manage and monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisassociateIpamResourceDiscovery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    ActionDisassociateIpamResourceDiscoveryRequest | ActionDisassociateIpamResourceDiscoveryRequestDict
                ]("body", body),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_ipam_resource_discovery(
        self,
        body: ActionModifyIpamResourceDiscoveryRequest | ActionModifyIpamResourceDiscoveryRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies a resource discovery. A resource discovery is an IPAM component that enables IPAM to manage and
        monitor resources that belong to the owning account.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyIpamResourceDiscovery"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyIpamResourceDiscoveryRequest | ActionModifyIpamResourceDiscoveryRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
