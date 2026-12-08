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
from ..models.action_associate_dhcp_options_request import (
    ActionAssociateDhcpOptionsRequest,
    ActionAssociateDhcpOptionsRequestDict,
)
from ..models.action_create_dhcp_options_request import (
    ActionCreateDhcpOptionsRequest,
    ActionCreateDhcpOptionsRequestDict,
)
from ..models.action_delete_dhcp_options_request import (
    ActionDeleteDhcpOptionsRequest,
    ActionDeleteDhcpOptionsRequestDict,
)
from ..models.action_describe_dhcp_options_request import (
    ActionDescribeDhcpOptionsRequest,
    ActionDescribeDhcpOptionsRequestDict,
)
from ..server.server import Server


class DhcpOption:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DhcpOptionWithRawResponse(client, server, auth)

    def associate_dhcp_options(
        self,
        body: ActionAssociateDhcpOptionsRequest | ActionAssociateDhcpOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a set of DHCP options (that you've previously created) with the specified VPC, or associates no
        DHCP options with the VPC. After you associate the options with the VPC, any existing instances and all new
        instances that you launch in that VPC use the options. You don't need to restart or relaunch the instances. They
        automatically pick up the changes within a few hours, depending on how frequently the instance renews its DHCP
        lease. You can explicitly renew the lease using the operating system on the instance. For more information, see
        DHCP option sets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.associate_dhcp_options(body, request_options=request_options))

    def create_dhcp_options(
        self,
        body: ActionCreateDhcpOptionsRequest | ActionCreateDhcpOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a custom set of DHCP options. After you create a DHCP option set, you associate it with a VPC. After
        you associate a DHCP option set with a VPC, all existing and newly launched instances in the VPC use this set of
        DHCP options. The following are the individual DHCP options you can specify. For more information, see DHCP
        option sets in the Amazon VPC User Guide. domain-name - If you're using AmazonProvidedDNS in us-east-1, specify
        ec2.internal. If you're using AmazonProvidedDNS in any other Region, specify region.compute.internal. Otherwise,
        specify a custom domain name. This value is used to complete unqualified DNS hostnames. Some Linux operating
        systems accept multiple domain names separated by spaces. However, Windows and other Linux operating systems
        treat the value as a single domain, which results in unexpected behavior. If your DHCP option set is associated
        with a VPC that has instances running operating systems that treat the value as a single domain, specify only
        one domain name. domain-name-servers - The IP addresses of up to four DNS servers, or AmazonProvidedDNS. To
        specify multiple domain name servers in a single parameter, separate the IP addresses using comma

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_dhcp_options(body, request_options=request_options))

    def delete_dhcp_options(
        self,
        body: ActionDeleteDhcpOptionsRequest | ActionDeleteDhcpOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified set of DHCP options. You must disassociate the set of DHCP options before you can
        delete it. You can disassociate the set of DHCP options by associating either a new set of options or the
        default set of options with the VPC.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_dhcp_options(body, request_options=request_options))

    def describe_dhcp_options(
        self,
        body: ActionDescribeDhcpOptionsRequest | ActionDescribeDhcpOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your DHCP option sets. The default is to describe all your DHCP option sets. Alternatively, you can
        specify specific DHCP option set IDs or filter the results to include only the DHCP option sets that match
        specific criteria. For more information, see DHCP option sets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_dhcp_options(body, request_options=request_options))

    @property
    def with_raw_response(self) -> DhcpOptionWithRawResponse:
        return self._with_raw_response


class AsyncDhcpOption:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDhcpOptionWithRawResponse(client, server, auth)

    async def associate_dhcp_options(
        self,
        body: ActionAssociateDhcpOptionsRequest | ActionAssociateDhcpOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Associates a set of DHCP options (that you've previously created) with the specified VPC, or associates no
        DHCP options with the VPC. After you associate the options with the VPC, any existing instances and all new
        instances that you launch in that VPC use the options. You don't need to restart or relaunch the instances. They
        automatically pick up the changes within a few hours, depending on how frequently the instance renews its DHCP
        lease. You can explicitly renew the lease using the operating system on the instance. For more information, see
        DHCP option sets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.associate_dhcp_options(body, request_options=request_options))

    async def create_dhcp_options(
        self,
        body: ActionCreateDhcpOptionsRequest | ActionCreateDhcpOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a custom set of DHCP options. After you create a DHCP option set, you associate it with a VPC. After
        you associate a DHCP option set with a VPC, all existing and newly launched instances in the VPC use this set of
        DHCP options. The following are the individual DHCP options you can specify. For more information, see DHCP
        option sets in the Amazon VPC User Guide. domain-name - If you're using AmazonProvidedDNS in us-east-1, specify
        ec2.internal. If you're using AmazonProvidedDNS in any other Region, specify region.compute.internal. Otherwise,
        specify a custom domain name. This value is used to complete unqualified DNS hostnames. Some Linux operating
        systems accept multiple domain names separated by spaces. However, Windows and other Linux operating systems
        treat the value as a single domain, which results in unexpected behavior. If your DHCP option set is associated
        with a VPC that has instances running operating systems that treat the value as a single domain, specify only
        one domain name. domain-name-servers - The IP addresses of up to four DNS servers, or AmazonProvidedDNS. To
        specify multiple domain name servers in a single parameter, separate the IP addresses using comma

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_dhcp_options(body, request_options=request_options))

    async def delete_dhcp_options(
        self,
        body: ActionDeleteDhcpOptionsRequest | ActionDeleteDhcpOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified set of DHCP options. You must disassociate the set of DHCP options before you can
        delete it. You can disassociate the set of DHCP options by associating either a new set of options or the
        default set of options with the VPC.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_dhcp_options(body, request_options=request_options))

    async def describe_dhcp_options(
        self,
        body: ActionDescribeDhcpOptionsRequest | ActionDescribeDhcpOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes your DHCP option sets. The default is to describe all your DHCP option sets. Alternatively, you can
        specify specific DHCP option set IDs or filter the results to include only the DHCP option sets that match
        specific criteria. For more information, see DHCP option sets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_dhcp_options(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDhcpOptionWithRawResponse:
        return self._with_raw_response


class DhcpOptionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_dhcp_options(
        self,
        body: ActionAssociateDhcpOptionsRequest | ActionAssociateDhcpOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates a set of DHCP options (that you've previously created) with the specified VPC, or associates no
        DHCP options with the VPC. After you associate the options with the VPC, any existing instances and all new
        instances that you launch in that VPC use the options. You don't need to restart or relaunch the instances. They
        automatically pick up the changes within a few hours, depending on how frequently the instance renews its DHCP
        lease. You can explicitly renew the lease using the operating system on the instance. For more information, see
        DHCP option sets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateDhcpOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateDhcpOptionsRequest | ActionAssociateDhcpOptionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def create_dhcp_options(
        self,
        body: ActionCreateDhcpOptionsRequest | ActionCreateDhcpOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a custom set of DHCP options. After you create a DHCP option set, you associate it with a VPC. After
        you associate a DHCP option set with a VPC, all existing and newly launched instances in the VPC use this set of
        DHCP options. The following are the individual DHCP options you can specify. For more information, see DHCP
        option sets in the Amazon VPC User Guide. domain-name - If you're using AmazonProvidedDNS in us-east-1, specify
        ec2.internal. If you're using AmazonProvidedDNS in any other Region, specify region.compute.internal. Otherwise,
        specify a custom domain name. This value is used to complete unqualified DNS hostnames. Some Linux operating
        systems accept multiple domain names separated by spaces. However, Windows and other Linux operating systems
        treat the value as a single domain, which results in unexpected behavior. If your DHCP option set is associated
        with a VPC that has instances running operating systems that treat the value as a single domain, specify only
        one domain name. domain-name-servers - The IP addresses of up to four DNS servers, or AmazonProvidedDNS. To
        specify multiple domain name servers in a single parameter, separate the IP addresses using comma

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDhcpOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateDhcpOptionsRequest | ActionCreateDhcpOptionsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_dhcp_options(
        self,
        body: ActionDeleteDhcpOptionsRequest | ActionDeleteDhcpOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified set of DHCP options. You must disassociate the set of DHCP options before you can
        delete it. You can disassociate the set of DHCP options by associating either a new set of options or the
        default set of options with the VPC.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDhcpOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteDhcpOptionsRequest | ActionDeleteDhcpOptionsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_dhcp_options(
        self,
        body: ActionDescribeDhcpOptionsRequest | ActionDescribeDhcpOptionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your DHCP option sets. The default is to describe all your DHCP option sets. Alternatively, you can
        specify specific DHCP option set IDs or filter the results to include only the DHCP option sets that match
        specific criteria. For more information, see DHCP option sets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDhcpOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDhcpOptionsRequest | ActionDescribeDhcpOptionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncDhcpOptionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_dhcp_options(
        self,
        body: ActionAssociateDhcpOptionsRequest | ActionAssociateDhcpOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Associates a set of DHCP options (that you've previously created) with the specified VPC, or associates no
        DHCP options with the VPC. After you associate the options with the VPC, any existing instances and all new
        instances that you launch in that VPC use the options. You don't need to restart or relaunch the instances. They
        automatically pick up the changes within a few hours, depending on how frequently the instance renews its DHCP
        lease. You can explicitly renew the lease using the operating system on the instance. For more information, see
        DHCP option sets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=AssociateDhcpOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionAssociateDhcpOptionsRequest | ActionAssociateDhcpOptionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def create_dhcp_options(
        self,
        body: ActionCreateDhcpOptionsRequest | ActionCreateDhcpOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates a custom set of DHCP options. After you create a DHCP option set, you associate it with a VPC. After
        you associate a DHCP option set with a VPC, all existing and newly launched instances in the VPC use this set of
        DHCP options. The following are the individual DHCP options you can specify. For more information, see DHCP
        option sets in the Amazon VPC User Guide. domain-name - If you're using AmazonProvidedDNS in us-east-1, specify
        ec2.internal. If you're using AmazonProvidedDNS in any other Region, specify region.compute.internal. Otherwise,
        specify a custom domain name. This value is used to complete unqualified DNS hostnames. Some Linux operating
        systems accept multiple domain names separated by spaces. However, Windows and other Linux operating systems
        treat the value as a single domain, which results in unexpected behavior. If your DHCP option set is associated
        with a VPC that has instances running operating systems that treat the value as a single domain, specify only
        one domain name. domain-name-servers - The IP addresses of up to four DNS servers, or AmazonProvidedDNS. To
        specify multiple domain name servers in a single parameter, separate the IP addresses using comma

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateDhcpOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateDhcpOptionsRequest | ActionCreateDhcpOptionsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_dhcp_options(
        self,
        body: ActionDeleteDhcpOptionsRequest | ActionDeleteDhcpOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified set of DHCP options. You must disassociate the set of DHCP options before you can
        delete it. You can disassociate the set of DHCP options by associating either a new set of options or the
        default set of options with the VPC.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteDhcpOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteDhcpOptionsRequest | ActionDeleteDhcpOptionsRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_dhcp_options(
        self,
        body: ActionDescribeDhcpOptionsRequest | ActionDescribeDhcpOptionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes your DHCP option sets. The default is to describe all your DHCP option sets. Alternatively, you can
        specify specific DHCP option set IDs or filter the results to include only the DHCP option sets that match
        specific criteria. For more information, see DHCP option sets in the Amazon VPC User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeDhcpOptions"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeDhcpOptionsRequest | ActionDescribeDhcpOptionsRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
