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
from ..models.action_create_network_acl_request import ActionCreateNetworkAclRequest, ActionCreateNetworkAclRequestDict
from ..models.action_delete_network_acl_request import ActionDeleteNetworkAclRequest, ActionDeleteNetworkAclRequestDict
from ..models.action_describe_network_acls_request import (
    ActionDescribeNetworkAclsRequest,
    ActionDescribeNetworkAclsRequestDict,
)
from ..server.server import Server


class NetworkAclApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = NetworkAclApiWithRawResponse(client, server, auth)

    def create_network_acl(
        self,
        body: ActionCreateNetworkAclRequest | ActionCreateNetworkAclRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a network ACL in a VPC. Network ACLs provide an optional layer of security (in addition to security
        groups) for the instances in your VPC. For more information, see Network ACLs in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_network_acl(body, request_options=request_options))

    def delete_network_acl(
        self,
        body: ActionDeleteNetworkAclRequest | ActionDeleteNetworkAclRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified network ACL. You can't delete the ACL if it's associated with any subnets. You can't
        delete the default network ACL.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_network_acl(body, request_options=request_options))

    def describe_network_acls(
        self,
        body: ActionDescribeNetworkAclsRequest | ActionDescribeNetworkAclsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your network ACLs. The default is to describe all your network ACLs. Alternatively, you can specify
        specific network ACL IDs or filter the results to include only the network ACLs that match specific criteria.
        For more information, see Network ACLs in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_network_acls(body, request_options=request_options))

    @property
    def with_raw_response(self) -> NetworkAclApiWithRawResponse:
        return self._with_raw_response


class AsyncNetworkAclApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncNetworkAclApiWithRawResponse(client, server, auth)

    async def create_network_acl(
        self,
        body: ActionCreateNetworkAclRequest | ActionCreateNetworkAclRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a network ACL in a VPC. Network ACLs provide an optional layer of security (in addition to security
        groups) for the instances in your VPC. For more information, see Network ACLs in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_network_acl(body, request_options=request_options))

    async def delete_network_acl(
        self,
        body: ActionDeleteNetworkAclRequest | ActionDeleteNetworkAclRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified network ACL. You can't delete the ACL if it's associated with any subnets. You can't
        delete the default network ACL.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_network_acl(body, request_options=request_options))

    async def describe_network_acls(
        self,
        body: ActionDescribeNetworkAclsRequest | ActionDescribeNetworkAclsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your network ACLs. The default is to describe all your network ACLs. Alternatively, you can specify
        specific network ACL IDs or filter the results to include only the network ACLs that match specific criteria.
        For more information, see Network ACLs in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_network_acls(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncNetworkAclApiWithRawResponse:
        return self._with_raw_response


class NetworkAclApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_network_acl(
        self,
        body: ActionCreateNetworkAclRequest | ActionCreateNetworkAclRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a network ACL in a VPC. Network ACLs provide an optional layer of security (in addition to security
        groups) for the instances in your VPC. For more information, see Network ACLs in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateNetworkAcl"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateNetworkAclRequest | ActionCreateNetworkAclRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_network_acl(
        self,
        body: ActionDeleteNetworkAclRequest | ActionDeleteNetworkAclRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified network ACL. You can't delete the ACL if it's associated with any subnets. You can't
        delete the default network ACL.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNetworkAcl"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteNetworkAclRequest | ActionDeleteNetworkAclRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_network_acls(
        self,
        body: ActionDescribeNetworkAclsRequest | ActionDescribeNetworkAclsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your network ACLs. The default is to describe all your network ACLs. Alternatively, you can specify
        specific network ACL IDs or filter the results to include only the network ACLs that match specific criteria.
        For more information, see Network ACLs in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNetworkAcls"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeNetworkAclsRequest | ActionDescribeNetworkAclsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncNetworkAclApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_network_acl(
        self,
        body: ActionCreateNetworkAclRequest | ActionCreateNetworkAclRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a network ACL in a VPC. Network ACLs provide an optional layer of security (in addition to security
        groups) for the instances in your VPC. For more information, see Network ACLs in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateNetworkAcl"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateNetworkAclRequest | ActionCreateNetworkAclRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_network_acl(
        self,
        body: ActionDeleteNetworkAclRequest | ActionDeleteNetworkAclRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified network ACL. You can't delete the ACL if it's associated with any subnets. You can't
        delete the default network ACL.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteNetworkAcl"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteNetworkAclRequest | ActionDeleteNetworkAclRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_network_acls(
        self,
        body: ActionDescribeNetworkAclsRequest | ActionDescribeNetworkAclsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your network ACLs. The default is to describe all your network ACLs. Alternatively, you can specify
        specific network ACL IDs or filter the results to include only the network ACLs that match specific criteria.
        For more information, see Network ACLs in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeNetworkAcls"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeNetworkAclsRequest | ActionDescribeNetworkAclsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
