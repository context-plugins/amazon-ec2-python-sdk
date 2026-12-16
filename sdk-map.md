<!-- Generated file — do not edit; regenerated with the SDK. -->

# SDK map — Amazon Ec2 (Python)

> A generated table of contents for this SDK. Consult this map and its sub-pages to learn signatures, error types, and server/auth wiring **by lookup**. Model shapes and enum values are *not* duplicated here — the map names the module declaring each type; read the shape there. Every name is the emitted spelling, so a wrong one fails at import rather than working silently.

|  |  |
| --- | --- |
| SDK display name | Amazon Ec2 |
| Root package | `amazon_ec2` |
| Distribution name | `amazon-ec2` |
| Requires | Python 3.10 or later |
| API spec version | `2016-11-15` |
| Generator | APIMatic |

Staleness check: the API spec version above changes when the SDK is regenerated from a new spec, and the package version is what `pip show` reports for the installed SDK. If a lookup here fails at import, re-read the module named in the row.

All `Source` paths on this map and its sub-pages are relative to the **SDK root** — the directory holding this file and `pyproject.toml` — never to the page that carries them. Open them as-is from the SDK root; if the SDK sits under a subdirectory of a larger repo, prefix that subdirectory.

---

## Getting a client

### Synchronous client

```python
from amazon_ec2 import AmazonEc2Client

client = AmazonEc2Client(sigv4="YOUR_API_KEY")

# TODO: call endpoints here -- see api-reference.md

client.close()
```

Alternatively, scope it — `with AmazonEc2Client(...) as client:` closes the pool on exit.

### Asynchronous client

```python
from asyncio import run

from amazon_ec2 import AsyncAmazonEc2Client


async def main() -> None:
    client = AsyncAmazonEc2Client(sigv4="YOUR_API_KEY")
    # TODO: call endpoints here, awaiting each -- see api-reference.md
    await client.aclose()


run(main())
```

Alternatively, scope it — `async with AsyncAmazonEc2Client(...) as client:` closes the pool on exit.

`AsyncClient` (`amazon_ec2/async_client.py`) mirrors `Client` method for method, each endpoint method a coroutine. It takes the same keywords, except that each client accepts only its own transport and — where the **Async Type** column differs — only its own flavour.

`Client` and `AsyncClient` are aliases of `AmazonEc2Client` and `AsyncAmazonEc2Client` — the names tracebacks and `repr()` show; all four import from the root.

`close()` / `aclose()` closes the transport even when you supplied one via `custom_http_client=` / `custom_async_http_client=`, and a closed client cannot be reused.

Every API group is a property on the client (e.g. `client.address_transfer_api`). Every constructor argument is optional and keyword-only. Sources: `amazon_ec2/client.py`, `amazon_ec2/async_client.py`:

| Keyword | Sync Type | Async Type | Default |
| --- | --- | --- | --- |
| `server_config` | `ServerConfigOrDict \| None` | `ServerConfigOrDict \| None` | `None` |
| `timeout` | `float` | `float` | `30.0` seconds |
| `retry_options` | `int \| RetryOptionsOrDict \| None` | `int \| RetryOptionsOrDict \| None` | `None` |
| `logging_options` | `LoggingOptionsOrDict \| None` | `LoggingOptionsOrDict \| None` | `None` |
| `hooks` | `Sequence[SdkHook] \| SdkHooksDict \| None` | `Sequence[AsyncSdkHook] \| AsyncSdkHooksDict \| None` | `None` |
| `custom_http_client` | `HttpClient \| None` | — | `None` |
| `custom_async_http_client` | — | `AsyncHttpClient \| None` | `None` |
| `sigv4` | `str \| Callable[[], str] \| None` | `str \| Callable[[], Awaitable[str]] \| None` | `None` |

The types those columns name — where each imports from and, for a credentials dict, its keys:

| Type | Import from | Shape |
| --- | --- | --- |
| `ServerConfigOrDict` | `amazon_ec2.server` | keys as the Servers & auth tables read |
| `RetryOptionsOrDict` | `amazon_ec2.core` | a retry count, `RetryOptions`, or a dict: `max_retries: int` · `initial_delay: float` · `backoff_factor: float` · `max_delay: float` · `max_jitter: float` · `status_codes_to_retry: frozenset[int]` · `http_methods_to_retry: frozenset[HttpMethod]` |
| `LoggingOptionsOrDict` | `amazon_ec2.core` | `LoggingOptions` or a dict: `log_request_headers: bool` · `log_response_headers: bool` · `log_request_body: bool` · `body_size_limit: int` · `redaction_placeholder: str` · `unmask_headers: AbstractSet[str]` · `mask_headers: AbstractSet[str]` · `mask_keys: AbstractSet[str]` |
| `SdkHook` | `amazon_ec2.core` | protocol — `before_request(request: HttpRequest, context: HookContext) -> HttpRequest` · `after_response(response: HttpResponse, context: HookContext) -> HttpResponse`; subclass it and override either, or pass plain functions as an `SdkHooksDict` |
| `SdkHooksDict` | `amazon_ec2.core` | dict — `on_request`: functions `(HttpRequest, HookContext) -> HttpRequest` · `on_response`: functions `(HttpResponse, HookContext) -> HttpResponse`; both optional, the `on_request` ones run first, any other key is ignored |
| `HttpClient` | `amazon_ec2.core` | protocol — `send(request: HttpRequest) -> HttpResponse` · `close()`; `send` returns once the head has arrived and never reads the body, and raises `SdkConnectionError` (from `core`; `SdkTimeoutError` for a timeout) when no response arrives, as the response's reads do for a body they cannot deliver, naming the call as `request.method` and `safe_url(request.url)` — anything else it raises is never retried |
| `Callable` | `amazon_ec2.core` | — |
| `AsyncSdkHook` | `amazon_ec2.core` | protocol — the same two methods as `async def`, taking `AsyncHookContext` and `AsyncHttpResponse`; `async def` functions go in an `AsyncSdkHooksDict` |
| `AsyncSdkHooksDict` | `amazon_ec2.core` | dict — the same two keys, each function `async def`, taking `AsyncHookContext` and, for a response, `AsyncHttpResponse` |
| `AsyncHttpClient` | `amazon_ec2.core` | protocol — `async send(request: HttpRequest) -> AsyncHttpResponse` · `async aclose()`; the same obligation, awaited |
| `Awaitable` | `amazon_ec2.core` | — |

### Retries — on by default

`retry_options` left at `None` applies the default `RetryOptions` policy below, so an unconfigured client **retries**: a request whose method is in `http_methods_to_retry` is sent again when it gets a status in `status_codes_to_retry`, or no response at all, and the last outcome reaches you only once its retries are spent. A body that cannot be re-sent byte for byte — a streamed file upload — is never retried. `retry_options=0` (or `{"max_retries": 0}`) turns retrying off; a bare count sets `max_retries` and leaves every other field at its default.

`RetryOptions` fields (source: `amazon_ec2/core/retries.py`). Pass only the fields you change; each one left out takes its default:

| Field | Type | Default |
| --- | --- | --- |
| `max_retries` | `int` | `3` |
| `initial_delay` | `float` (seconds) | `1.0` |
| `backoff_factor` | `float` | `2.0` |
| `max_delay` | `float` (seconds) | `60.0` |
| `max_jitter` | `float` (seconds) | `0.5` |
| `status_codes_to_retry` | `frozenset[int]` | `frozenset({408, 429, 500, 502, 503, 504})` |
| `http_methods_to_retry` | `frozenset[HttpMethod]` | `frozenset({"GET", "HEAD", "PUT", "OPTIONS"})` |

The wait before retry *n* is `initial_delay × backoff_factor^(n−1)` plus up to `max_jitter` of random delay, the sum capped at `max_delay`; a `Retry-After` header replaces it, trimmed to `max_delay`.

A single call overrides two of these through `request_options` (`amazon_ec2/core/request_options.py`): `max_retries` and `status_codes_to_retry`, each merged over the client's policy field by field — `request_options={"max_retries": 0}` turns retrying off for that one call and leaves every other call alone.

### Logging — off by default

Every HTTP exchange is written through the standard `logging` module under the `amazon_ec2` logger, and the SDK configures nothing itself. Set that logger's level to turn it on: INFO writes the request line and a 2xx response line, WARNING a non-2xx response line and each retry, ERROR a call that ends in an exception, and DEBUG the header dumps and the request body that the flags below turn on. Or set `AMAZON_EC2_LOG=info|debug` before the process starts: it sets the level, turns the three flags on for `debug`, and adds a stderr handler only where nothing listens.

`LoggingOptions` fields (source: `amazon_ec2/core/logging.py`). Pass only the fields you change; each one left out takes its default, and a name set you pass replaces its default:

| Field | Type | Default |
| --- | --- | --- |
| `log_request_headers` | `bool` | `False` |
| `log_response_headers` | `bool` | `False` |
| `log_request_body` | `bool` | `False` |
| `body_size_limit` | `int` (bytes) | `32768` |
| `redaction_placeholder` | `str` | `"REDACTED"` |
| `unmask_headers` | `AbstractSet[str]` | `frozenset()` |
| `mask_headers` | `AbstractSet[str]` | `frozenset()` |
| `mask_keys` | `AbstractSet[str]` | `frozenset({"sig", "signature", "access_token", "apikey", "api_key", "client_secret", "password", "refresh_token", "code", "assertion", "client_assertion"})` |

A single call is quietened through `request_options` (`amazon_ec2/core/request_options.py`): `log_level`, a `logging` level constant, is a floor below which that call's records are not written; it never turns a dump or the body on. A header value prints `REDACTED` unless its name is on the runtime's safe list, a query value unless its key is a paging name, and a form field whose key is in `mask_keys` always; a JSON body prints as sent; a response body is never logged.

### Hooks — none by default

A hook is caller code run on every attempt of every request, retries included (source: `amazon_ec2/core/hooks.py`). `before_request` runs after authentication and before the request line is logged, and returns the request to send: the one it was given, or a `dataclasses.replace` of it. `after_response` runs after the response line and the 401 check and before the retry decision, and returns the response the call acts on. The client's hooks run first, in order, then the call's.

A single call adds hooks through `request_options` (`amazon_ec2/core/request_options.py`): `hooks`, a list of hooks or an `SdkHooksDict`, appended to the client's and never replacing them. The client keeps the hooks it was given uncopied, so a list changed after construction is read by the next call. On the async client the per-call options are `AsyncRequestOptions`, whose `hooks` are `AsyncSdkHook` or an `AsyncSdkHooksDict`; a hook of the other flavour is a type error, and nothing is checked at run time.

A hook that raises ends the call with that exception, after any open response is closed. The one exception is `SdkConnectionError` raised from `before_request` naming the call, `safe_url(context.url)`: the attempt is retried as a failed send, under the same method and retry-count rules as a transport failure. Raised from `after_response`, it ends the call like any other exception.

---

## Error-handling model (read once — applies to every operation)

Every operation is reached in two response modes:

- **Parsed call.** Returns the decoded payload and raises `ApiError` on an error status, with the decoded body on `.error` and the status on `.status_code`.
- **Raw call.** Reached through `.with_raw_response`; returns `ApiResult` — `Success` or `Failure` — and never raises for an API error. Read `.payload` on a `Success` or `.error` on a `Failure`; both carry `.status_code` and `.headers`.

Everything a call raises derives from `SdkError`, so one `except SdkError` covers any number of calls; every member names the call as `.method` and `.url` and keeps what caused it on `__cause__`. Besides `ApiError`, three members raise in **both** modes: `ResponseDecodeError` for a body its declared type rejects, `SdkConnectionError` for no usable response (`SdkTimeoutError` when it timed out) and `AuthSchemeError` for a credential that could not be applied. `ApiError` and `ResponseDecodeError` are siblings, so `except ApiError` never catches a 2xx that broke its contract.

What `.error` holds is fixed per operation. There are two cases:

- **Case A — typed error.** The operation documents at least one error status, so `amazon_ec2/errors/` declares a union alias over the bodies those statuses map to — `RawError` is always its last arm, for any undocumented status — and `.error` is annotated with that alias. Narrow it with a `match` class pattern or `isinstance`. The operation blocks name the alias and the status each arm maps from.
- **Case B — raw error.** The operation documents no error status; `.error` is `RawError` (`amazon_ec2/core/results.py`): `status_code: int` · `content: bytes` · `text(encoding="utf-8"): str` · `json(): Any`.

Core runtime types (`amazon_ec2/core/`) — public members with their **declared types**, verbatim from source:

| Type | Public members | Source |
| --- | --- | --- |
| `SdkError` — the root of everything a call raises | `method: HttpMethod` · `url: str` — the path rendered, no query; the cause on `__cause__` | `amazon_ec2/core/exceptions.py` |
| `ApiError` — raised by every parsed call; `.error` is a Case A alias from `amazon_ec2/errors/` or `RawError` | `error: E` · `status_code: int` · `headers: Mapping[str, str]` · `method: HttpMethod` · `url: str` | `amazon_ec2/core/exceptions.py` |
| `ResponseDecodeError` — a body its declared type rejects, in both modes | `status_code: int` · `headers: Mapping[str, str]` · `method` · `url` | `amazon_ec2/core/exceptions.py` |
| `SdkConnectionError` — no usable response, in both modes | `method` · `url`; the HTTP library's exception on `__cause__` | `amazon_ec2/core/exceptions.py` |
| `SdkTimeoutError` — the `SdkConnectionError` that timed out | `timeout: float` · `method` · `url` | `amazon_ec2/core/exceptions.py` |
| `AuthSchemeError` — a credential that could not be applied, in both modes | `scheme_failures: tuple[Exception, ...]` · `method` · `url` | `amazon_ec2/core/exceptions.py` |
| `ApiResult[T, E]` — returned by every raw call; the `Success[T] \| Failure[E]` union | `payload: T` (on `Success`) · `error: E` (on `Failure`) · `status_code: int` · `headers: Mapping[str, str]` · `method: HttpMethod` · `url: str` (all four on either) | `amazon_ec2/core/results.py` |
| `RawError` | `status_code: int` · `content: bytes` · `text(encoding="utf-8"): str` · `json(): Any` | `amazon_ec2/core/results.py` |

Typed error bodies (the arms of a Case A alias) are ordinary models — no special handling. The operation's **Type sources** table gives the module that declares each one; read field names, declared types and JSON aliases there, as for any other model.

```python
try:
    client.operations.send_ssh_public_key(
        XAmzTargetSendSshPublicKey.AWSEC2_INSTANCE_CONNECT_SERVICE_SEND_SSH_PUBLIC_KEY
    )
except ApiError as e:
    # Case A — typed error: e.error is SendSshPublicKeyErrorBody.
    match e.error:
        case RawError():
            # Any other error status.
            print(e.status_code, e.error.text())
except ResponseDecodeError as e:
    # Body rejected by its declared type.
    print(f"{e.status_code}: undecodable body ({type(e.__cause__).__name__})")
except SdkTimeoutError as e:
    # No response, body or next event in time.
    print(f"{e.method} {e.url} timed out after {e.timeout} s")
except SdkConnectionError as e:
    # Refused, dropped, or cut off mid-body.
    print(f"{e.method} {e.url} could not connect: {e.__cause__!r}")
except AuthSchemeError as e:
    # A credential could not be applied; one failure per scheme tried.
    for failure in e.scheme_failures:
        print(f"{e.method} {e.url} unauthenticated: {failure}")
except SdkError as e:
    # A member added later.
    print(e)
except Exception as e:
    # Not a call failure: input refused before sending (ValueError), a handler you wrote raising, or a bug here.
    print(f"not a call failure: {e!r}")
    raise e
```

**Raw (`.with_raw_response`) variants: present on every operation** — the same call returns `ApiResult` instead of raising, with the same body on `Failure.error`. Of **824 operations**, **2 are Case A (typed)** and **822 are Case B (raw)**.

---

## Operations — by controller (124 pages, 824 operations)

Each links to a sub-page with one block per operation, headed by its full accessor path: the HTTP verb and route (for a mock, a raw request or a provider-side log — never reconstruct it from the method name), the sync parsed signature with its required positional parameters, each parameter's role and — where it differs — wire name, both return types, and its error case — **Case A** names the alias and the status each arm maps from, **Case B** names `RawError`. Every block also carries a **Type sources** table — every *generated* type it names, with the module that declares it. A runtime type — a file alias, a date/time or byte converter — is not listed there.

**Each block states what is specific to its operation. Everything below holds for every operation, and blocks never restate it — silence means the default applies.**

| Applies to every operation | Stated where |
| --- | --- |
| **Four spellings, one signature** — the same method name and parameters on `Client` and `AsyncClient`, each also reachable through `.with_raw_response`; the async twin is a coroutine to `await`, with the same return types and error case, and where the **Async Type** column differs, pass the type it names | Getting a client |
| **No SDK paging helper** — the call returns one response, not a `Paginator`, so the SDK never fetches a second page for you. | here; **python-configuration-resilience** § *Pagination* (how to loop pages yourself, and the page cap) |
| **Parsed raises, raw returns** — `ApiError` versus `ApiResult` | Error-handling model |
| **Case B error is always `RawError`** — also the last arm of every Case A alias, where a block's **Error arms** bullet ends in it | Error-handling model |
| **A trailing `request_options`** — keyword-only and optional, for per-call overrides such as a timeout, extra headers, `max_retries`, `status_codes_to_retry`, `log_level` or `hooks`; every signature ends with it | here (`amazon_ec2/core/request_options.py`), Retries, Logging, Hooks |
| **Each operation names its own server** — this SDK declares several, so every block carries a **Server** bullet with the server's key in `server_config=` | its block |
| **Parameter names are literal** — signatures are generated code verbatim, and everything behind the bare `*` must be passed by name | here |
| **A parameter's wire name is its Python name** — sent as-is on the path, query string, header or body, unless the block's **Params** bullet carries a wire name beside the role | here |

**The operation's behavioural prose lives on the operation itself**, as the method's docstring in the module named at the top of its page, and again in `api-reference.md` with a per-parameter description and a usage sample. Blocks here give you the contract — names, types, shapes, errors. Where an operation's *semantics* decide what you must pass, that is what the docstring settles; read it there rather than filling it in from memory.

Sub-pages chunk per `###` block: each block is self-contained given the table above, and assumes this page is loaded beside it.

| Controller | Class | Ops | Page |
| --- | --- | --- | --- |
| `client.address_transfer_api` | `AddressTransferApi` / `AsyncAddressTransferApi` | 4 | [map/operations/address_transfer_api.md](map/operations/address_transfer_api.md) |
| `client.allowed_images_setting` | `AllowedImagesSetting` / `AsyncAllowedImagesSetting` | 3 | [map/operations/allowed_images_setting.md](map/operations/allowed_images_setting.md) |
| `client.amis` | `Amis` / `AsyncAmis` | 3 | [map/operations/amis.md](map/operations/amis.md) |
| `client.application_status_check` | `ApplicationStatusCheck` / `AsyncApplicationStatusCheck` | 6 | [map/operations/application_status_check.md](map/operations/application_status_check.md) |
| `client.aws_network_performance_metric_subscription` | `AwsNetworkPerformanceMetricSubscription` / `AsyncAwsNetworkPerformanceMetricSubscription` | 3 | [map/operations/aws_network_performance_metric_subscription.md](map/operations/aws_network_performance_metric_subscription.md) |
| `client.capacity_manager_data_export` | `CapacityManagerDataExport` / `AsyncCapacityManagerDataExport` | 3 | [map/operations/capacity_manager_data_export.md](map/operations/capacity_manager_data_export.md) |
| `client.capacity_reservation_api` | `CapacityReservationApi` / `AsyncCapacityReservationApi` | 5 | [map/operations/capacity_reservation_api.md](map/operations/capacity_reservation_api.md) |
| `client.capacity_reservation_fleet_api` | `CapacityReservationFleetApi` / `AsyncCapacityReservationFleetApi` | 4 | [map/operations/capacity_reservation_fleet_api.md](map/operations/capacity_reservation_fleet_api.md) |
| `client.carrier_gateway_api` | `CarrierGatewayApi` / `AsyncCarrierGatewayApi` | 3 | [map/operations/carrier_gateway_api.md](map/operations/carrier_gateway_api.md) |
| `client.client_vpn_endpoint_api` | `ClientVpnEndpointApi` / `AsyncClientVpnEndpointApi` | 4 | [map/operations/client_vpn_endpoint_api.md](map/operations/client_vpn_endpoint_api.md) |
| `client.client_vpn_endpoint_authorization_policy` | `ClientVpnEndpointAuthorizationPolicy` / `AsyncClientVpnEndpointAuthorizationPolicy` | 3 | [map/operations/client_vpn_endpoint_authorization_policy.md](map/operations/client_vpn_endpoint_authorization_policy.md) |
| `client.client_vpn_route_api` | `ClientVpnRouteApi` / `AsyncClientVpnRouteApi` | 3 | [map/operations/client_vpn_route_api.md](map/operations/client_vpn_route_api.md) |
| `client.client_vpn_target_network` | `ClientVpnTargetNetwork` / `AsyncClientVpnTargetNetwork` | 3 | [map/operations/client_vpn_target_network.md](map/operations/client_vpn_target_network.md) |
| `client.coip_pool_api` | `CoipPoolApi` / `AsyncCoipPoolApi` | 3 | [map/operations/coip_pool_api.md](map/operations/coip_pool_api.md) |
| `client.customer_gateway_api` | `CustomerGatewayApi` / `AsyncCustomerGatewayApi` | 3 | [map/operations/customer_gateway_api.md](map/operations/customer_gateway_api.md) |
| `client.declarative_policies_report_api` | `DeclarativePoliciesReportApi` / `AsyncDeclarativePoliciesReportApi` | 3 | [map/operations/declarative_policies_report_api.md](map/operations/declarative_policies_report_api.md) |
| `client.dhcp_option` | `DhcpOption` / `AsyncDhcpOption` | 4 | [map/operations/dhcp_option.md](map/operations/dhcp_option.md) |
| `client.ebs_default_kms_key_id` | `EbsDefaultKmsKeyId` / `AsyncEbsDefaultKmsKeyId` | 3 | [map/operations/ebs_default_kms_key_id.md](map/operations/ebs_default_kms_key_id.md) |
| `client.ebs_encryption` | `EbsEncryption` / `AsyncEbsEncryption` | 3 | [map/operations/ebs_encryption.md](map/operations/ebs_encryption.md) |
| `client.egress_only_internet_gateway_api` | `EgressOnlyInternetGatewayApi` / `AsyncEgressOnlyInternetGatewayApi` | 3 | [map/operations/egress_only_internet_gateway_api.md](map/operations/egress_only_internet_gateway_api.md) |
| `client.elastic_ips` | `ElasticIps` / `AsyncElasticIps` | 3 | [map/operations/elastic_ips.md](map/operations/elastic_ips.md) |
| `client.fast_snapshot_restore` | `FastSnapshotRestore` / `AsyncFastSnapshotRestore` | 3 | [map/operations/fast_snapshot_restore.md](map/operations/fast_snapshot_restore.md) |
| `client.fleet` | `Fleet` / `AsyncFleet` | 4 | [map/operations/fleet.md](map/operations/fleet.md) |
| `client.flow_log_api` | `FlowLogApi` / `AsyncFlowLogApi` | 3 | [map/operations/flow_log_api.md](map/operations/flow_log_api.md) |
| `client.fpga_image_api` | `FpgaImageApi` / `AsyncFpgaImageApi` | 3 | [map/operations/fpga_image_api.md](map/operations/fpga_image_api.md) |
| `client.fpga_image_attribute_api` | `FpgaImageAttributeApi` / `AsyncFpgaImageAttributeApi` | 3 | [map/operations/fpga_image_attribute_api.md](map/operations/fpga_image_attribute_api.md) |
| `client.image_api` | `ImageApi` / `AsyncImageApi` | 10 | [map/operations/image_api.md](map/operations/image_api.md) |
| `client.image_attribute_api` | `ImageAttributeApi` / `AsyncImageAttributeApi` | 3 | [map/operations/image_attribute_api.md](map/operations/image_attribute_api.md) |
| `client.image_usage_report_api` | `ImageUsageReportApi` / `AsyncImageUsageReportApi` | 3 | [map/operations/image_usage_report_api.md](map/operations/image_usage_report_api.md) |
| `client.instance_attribute_api` | `InstanceAttributeApi` / `AsyncInstanceAttributeApi` | 3 | [map/operations/instance_attribute_api.md](map/operations/instance_attribute_api.md) |
| `client.instance_connect_endpoint` | `InstanceConnectEndpoint` / `AsyncInstanceConnectEndpoint` | 4 | [map/operations/instance_connect_endpoint.md](map/operations/instance_connect_endpoint.md) |
| `client.instance_event_notification_attribute` | `InstanceEventNotificationAttribute` / `AsyncInstanceEventNotificationAttribute` | 3 | [map/operations/instance_event_notification_attribute.md](map/operations/instance_event_notification_attribute.md) |
| `client.instance_event_window_api` | `InstanceEventWindowApi` / `AsyncInstanceEventWindowApi` | 6 | [map/operations/instance_event_window_api.md](map/operations/instance_event_window_api.md) |
| `client.instances` | `Instances` / `AsyncInstances` | 8 | [map/operations/instances.md](map/operations/instances.md) |
| `client.internet_gateway_api` | `InternetGatewayApi` / `AsyncInternetGatewayApi` | 5 | [map/operations/internet_gateway_api.md](map/operations/internet_gateway_api.md) |
| `client.ipam_api` | `IpamApi` / `AsyncIpamApi` | 4 | [map/operations/ipam_api.md](map/operations/ipam_api.md) |
| `client.ipam_byoasn` | `IpamByoasn` / `AsyncIpamByoasn` | 3 | [map/operations/ipam_byoasn.md](map/operations/ipam_byoasn.md) |
| `client.ipam_external_resource_verification_token_api` | `IpamExternalResourceVerificationTokenApi` / `AsyncIpamExternalResourceVerificationTokenApi` | 3 | [map/operations/ipam_external_resource_verification_token_api.md](map/operations/ipam_external_resource_verification_token_api.md) |
| `client.ipam_internet_registry_association_api` | `IpamInternetRegistryAssociationApi` / `AsyncIpamInternetRegistryAssociationApi` | 4 | [map/operations/ipam_internet_registry_association_api.md](map/operations/ipam_internet_registry_association_api.md) |
| `client.ipam_policy_api` | `IpamPolicyApi` / `AsyncIpamPolicyApi` | 5 | [map/operations/ipam_policy_api.md](map/operations/ipam_policy_api.md) |
| `client.ipam_pool_api` | `IpamPoolApi` / `AsyncIpamPoolApi` | 4 | [map/operations/ipam_pool_api.md](map/operations/ipam_pool_api.md) |
| `client.ipam_pool_allocation_api` | `IpamPoolAllocationApi` / `AsyncIpamPoolAllocationApi` | 3 | [map/operations/ipam_pool_allocation_api.md](map/operations/ipam_pool_allocation_api.md) |
| `client.ipam_prefix_list_resolver_api` | `IpamPrefixListResolverApi` / `AsyncIpamPrefixListResolverApi` | 4 | [map/operations/ipam_prefix_list_resolver_api.md](map/operations/ipam_prefix_list_resolver_api.md) |
| `client.ipam_prefix_list_resolver_target_api` | `IpamPrefixListResolverTargetApi` / `AsyncIpamPrefixListResolverTargetApi` | 4 | [map/operations/ipam_prefix_list_resolver_target_api.md](map/operations/ipam_prefix_list_resolver_target_api.md) |
| `client.ipam_resource_discovery_api` | `IpamResourceDiscoveryApi` / `AsyncIpamResourceDiscoveryApi` | 6 | [map/operations/ipam_resource_discovery_api.md](map/operations/ipam_resource_discovery_api.md) |
| `client.ipam_routing_policy_registration_api` | `IpamRoutingPolicyRegistrationApi` / `AsyncIpamRoutingPolicyRegistrationApi` | 5 | [map/operations/ipam_routing_policy_registration_api.md](map/operations/ipam_routing_policy_registration_api.md) |
| `client.ipam_scope_api` | `IpamScopeApi` / `AsyncIpamScopeApi` | 4 | [map/operations/ipam_scope_api.md](map/operations/ipam_scope_api.md) |
| `client.keypairs` | `Keypairs` / `AsyncKeypairs` | 4 | [map/operations/keypairs.md](map/operations/keypairs.md) |
| `client.launch_template_version_api` | `LaunchTemplateVersionApi` / `AsyncLaunchTemplateVersionApi` | 3 | [map/operations/launch_template_version_api.md](map/operations/launch_template_version_api.md) |
| `client.launch_templates` | `LaunchTemplates` / `AsyncLaunchTemplates` | 4 | [map/operations/launch_templates.md](map/operations/launch_templates.md) |
| `client.local_gateway_route_api` | `LocalGatewayRouteApi` / `AsyncLocalGatewayRouteApi` | 4 | [map/operations/local_gateway_route_api.md](map/operations/local_gateway_route_api.md) |
| `client.local_gateway_route_table_api` | `LocalGatewayRouteTableApi` / `AsyncLocalGatewayRouteTableApi` | 3 | [map/operations/local_gateway_route_table_api.md](map/operations/local_gateway_route_table_api.md) |
| `client.local_gateway_route_table_virtual_interface_group_association_api` | `LocalGatewayRouteTableVirtualInterfaceGroupAssociationApi` / `AsyncLocalGatewayRouteTableVirtualInterfaceGroupAssociationApi` | 3 | [map/operations/local_gateway_route_table_virtual_interface_group_association_api.md](map/operations/local_gateway_route_table_virtual_interface_group_association_api.md) |
| `client.local_gateway_route_table_vpc_association_api` | `LocalGatewayRouteTableVpcAssociationApi` / `AsyncLocalGatewayRouteTableVpcAssociationApi` | 3 | [map/operations/local_gateway_route_table_vpc_association_api.md](map/operations/local_gateway_route_table_vpc_association_api.md) |
| `client.local_gateway_virtual_interface_api` | `LocalGatewayVirtualInterfaceApi` / `AsyncLocalGatewayVirtualInterfaceApi` | 3 | [map/operations/local_gateway_virtual_interface_api.md](map/operations/local_gateway_virtual_interface_api.md) |
| `client.local_gateway_virtual_interface_group_api` | `LocalGatewayVirtualInterfaceGroupApi` / `AsyncLocalGatewayVirtualInterfaceGroupApi` | 3 | [map/operations/local_gateway_virtual_interface_group_api.md](map/operations/local_gateway_virtual_interface_group_api.md) |
| `client.managed_prefix_list_api` | `ManagedPrefixListApi` / `AsyncManagedPrefixListApi` | 4 | [map/operations/managed_prefix_list_api.md](map/operations/managed_prefix_list_api.md) |
| `client.nat_gateway_api` | `NatGatewayApi` / `AsyncNatGatewayApi` | 3 | [map/operations/nat_gateway_api.md](map/operations/nat_gateway_api.md) |
| `client.network_acl_api` | `NetworkAclApi` / `AsyncNetworkAclApi` | 3 | [map/operations/network_acl_api.md](map/operations/network_acl_api.md) |
| `client.network_insights_access_scope_api` | `NetworkInsightsAccessScopeApi` / `AsyncNetworkInsightsAccessScopeApi` | 3 | [map/operations/network_insights_access_scope_api.md](map/operations/network_insights_access_scope_api.md) |
| `client.network_insights_path_api` | `NetworkInsightsPathApi` / `AsyncNetworkInsightsPathApi` | 3 | [map/operations/network_insights_path_api.md](map/operations/network_insights_path_api.md) |
| `client.network_interface_api` | `NetworkInterfaceApi` / `AsyncNetworkInterfaceApi` | 5 | [map/operations/network_interface_api.md](map/operations/network_interface_api.md) |
| `client.network_interface_attribute` | `NetworkInterfaceAttribute` / `AsyncNetworkInterfaceAttribute` | 3 | [map/operations/network_interface_attribute.md](map/operations/network_interface_attribute.md) |
| `client.network_interface_permission_api` | `NetworkInterfacePermissionApi` / `AsyncNetworkInterfacePermissionApi` | 3 | [map/operations/network_interface_permission_api.md](map/operations/network_interface_permission_api.md) |
| `client.operations` | `Operations` / `AsyncOperations` | 358 | [map/operations/operations.md](map/operations/operations.md) |
| `client.placement_group_api` | `PlacementGroupApi` / `AsyncPlacementGroupApi` | 3 | [map/operations/placement_group_api.md](map/operations/placement_group_api.md) |
| `client.public_ipv4_pool_api` | `PublicIpv4PoolApi` / `AsyncPublicIpv4PoolApi` | 3 | [map/operations/public_ipv4_pool_api.md](map/operations/public_ipv4_pool_api.md) |
| `client.regions` | `Regions` / `AsyncRegions` | 2 | [map/operations/regions.md](map/operations/regions.md) |
| `client.reserved_instances_listing_api` | `ReservedInstancesListingApi` / `AsyncReservedInstancesListingApi` | 3 | [map/operations/reserved_instances_listing_api.md](map/operations/reserved_instances_listing_api.md) |
| `client.route_server_api` | `RouteServerApi` / `AsyncRouteServerApi` | 6 | [map/operations/route_server_api.md](map/operations/route_server_api.md) |
| `client.route_server_endpoint_api` | `RouteServerEndpointApi` / `AsyncRouteServerEndpointApi` | 3 | [map/operations/route_server_endpoint_api.md](map/operations/route_server_endpoint_api.md) |
| `client.route_server_peer_api` | `RouteServerPeerApi` / `AsyncRouteServerPeerApi` | 3 | [map/operations/route_server_peer_api.md](map/operations/route_server_peer_api.md) |
| `client.route_server_propagation_api` | `RouteServerPropagationApi` / `AsyncRouteServerPropagationApi` | 3 | [map/operations/route_server_propagation_api.md](map/operations/route_server_propagation_api.md) |
| `client.route_table_api` | `RouteTableApi` / `AsyncRouteTableApi` | 5 | [map/operations/route_table_api.md](map/operations/route_table_api.md) |
| `client.secondary_network_api` | `SecondaryNetworkApi` / `AsyncSecondaryNetworkApi` | 3 | [map/operations/secondary_network_api.md](map/operations/secondary_network_api.md) |
| `client.secondary_subnet_api` | `SecondarySubnetApi` / `AsyncSecondarySubnetApi` | 3 | [map/operations/secondary_subnet_api.md](map/operations/secondary_subnet_api.md) |
| `client.security_groups` | `SecurityGroups` / `AsyncSecurityGroups` | 6 | [map/operations/security_groups.md](map/operations/security_groups.md) |
| `client.snapshot_api` | `SnapshotApi` / `AsyncSnapshotApi` | 7 | [map/operations/snapshot_api.md](map/operations/snapshot_api.md) |
| `client.snapshot_attribute` | `SnapshotAttribute` / `AsyncSnapshotAttribute` | 3 | [map/operations/snapshot_attribute.md](map/operations/snapshot_attribute.md) |
| `client.spot_datafeed_subscription_api` | `SpotDatafeedSubscriptionApi` / `AsyncSpotDatafeedSubscriptionApi` | 3 | [map/operations/spot_datafeed_subscription_api.md](map/operations/spot_datafeed_subscription_api.md) |
| `client.spot_fleet_request` | `SpotFleetRequest` / `AsyncSpotFleetRequest` | 3 | [map/operations/spot_fleet_request.md](map/operations/spot_fleet_request.md) |
| `client.spot_instances` | `SpotInstances` / `AsyncSpotInstances` | 2 | [map/operations/spot_instances.md](map/operations/spot_instances.md) |
| `client.subnet_api` | `SubnetApi` / `AsyncSubnetApi` | 3 | [map/operations/subnet_api.md](map/operations/subnet_api.md) |
| `client.subnet_cidr_reservation_api` | `SubnetCidrReservationApi` / `AsyncSubnetCidrReservationApi` | 3 | [map/operations/subnet_cidr_reservation_api.md](map/operations/subnet_cidr_reservation_api.md) |
| `client.tag_api` | `TagApi` / `AsyncTagApi` | 3 | [map/operations/tag_api.md](map/operations/tag_api.md) |
| `client.traffic_mirror_filter_api` | `TrafficMirrorFilterApi` / `AsyncTrafficMirrorFilterApi` | 3 | [map/operations/traffic_mirror_filter_api.md](map/operations/traffic_mirror_filter_api.md) |
| `client.traffic_mirror_filter_rule_api` | `TrafficMirrorFilterRuleApi` / `AsyncTrafficMirrorFilterRuleApi` | 4 | [map/operations/traffic_mirror_filter_rule_api.md](map/operations/traffic_mirror_filter_rule_api.md) |
| `client.traffic_mirror_session_api` | `TrafficMirrorSessionApi` / `AsyncTrafficMirrorSessionApi` | 4 | [map/operations/traffic_mirror_session_api.md](map/operations/traffic_mirror_session_api.md) |
| `client.traffic_mirror_target_api` | `TrafficMirrorTargetApi` / `AsyncTrafficMirrorTargetApi` | 3 | [map/operations/traffic_mirror_target_api.md](map/operations/traffic_mirror_target_api.md) |
| `client.transit_gateway_api` | `TransitGatewayApi` / `AsyncTransitGatewayApi` | 4 | [map/operations/transit_gateway_api.md](map/operations/transit_gateway_api.md) |
| `client.transit_gateway_client_vpn_attachment_api` | `TransitGatewayClientVpnAttachmentApi` / `AsyncTransitGatewayClientVpnAttachmentApi` | 3 | [map/operations/transit_gateway_client_vpn_attachment_api.md](map/operations/transit_gateway_client_vpn_attachment_api.md) |
| `client.transit_gateway_connect_api` | `TransitGatewayConnectApi` / `AsyncTransitGatewayConnectApi` | 3 | [map/operations/transit_gateway_connect_api.md](map/operations/transit_gateway_connect_api.md) |
| `client.transit_gateway_connect_peer_api` | `TransitGatewayConnectPeerApi` / `AsyncTransitGatewayConnectPeerApi` | 3 | [map/operations/transit_gateway_connect_peer_api.md](map/operations/transit_gateway_connect_peer_api.md) |
| `client.transit_gateway_metering_policy_api` | `TransitGatewayMeteringPolicyApi` / `AsyncTransitGatewayMeteringPolicyApi` | 4 | [map/operations/transit_gateway_metering_policy_api.md](map/operations/transit_gateway_metering_policy_api.md) |
| `client.transit_gateway_metering_policy_entry_api` | `TransitGatewayMeteringPolicyEntryApi` / `AsyncTransitGatewayMeteringPolicyEntryApi` | 3 | [map/operations/transit_gateway_metering_policy_entry_api.md](map/operations/transit_gateway_metering_policy_entry_api.md) |
| `client.transit_gateway_multicast_domain_api` | `TransitGatewayMulticastDomainApi` / `AsyncTransitGatewayMulticastDomainApi` | 5 | [map/operations/transit_gateway_multicast_domain_api.md](map/operations/transit_gateway_multicast_domain_api.md) |
| `client.transit_gateway_multicast_domain_association_api` | `TransitGatewayMulticastDomainAssociationApi` / `AsyncTransitGatewayMulticastDomainAssociationApi` | 3 | [map/operations/transit_gateway_multicast_domain_association_api.md](map/operations/transit_gateway_multicast_domain_association_api.md) |
| `client.transit_gateway_peering_attachment_api` | `TransitGatewayPeeringAttachmentApi` / `AsyncTransitGatewayPeeringAttachmentApi` | 5 | [map/operations/transit_gateway_peering_attachment_api.md](map/operations/transit_gateway_peering_attachment_api.md) |
| `client.transit_gateway_policy_table_api` | `TransitGatewayPolicyTableApi` / `AsyncTransitGatewayPolicyTableApi` | 5 | [map/operations/transit_gateway_policy_table_api.md](map/operations/transit_gateway_policy_table_api.md) |
| `client.transit_gateway_policy_table_entry_api` | `TransitGatewayPolicyTableEntryApi` / `AsyncTransitGatewayPolicyTableEntryApi` | 4 | [map/operations/transit_gateway_policy_table_entry_api.md](map/operations/transit_gateway_policy_table_entry_api.md) |
| `client.transit_gateway_prefix_list_reference_api` | `TransitGatewayPrefixListReferenceApi` / `AsyncTransitGatewayPrefixListReferenceApi` | 4 | [map/operations/transit_gateway_prefix_list_reference_api.md](map/operations/transit_gateway_prefix_list_reference_api.md) |
| `client.transit_gateway_route_api` | `TransitGatewayRouteApi` / `AsyncTransitGatewayRouteApi` | 4 | [map/operations/transit_gateway_route_api.md](map/operations/transit_gateway_route_api.md) |
| `client.transit_gateway_route_table_api` | `TransitGatewayRouteTableApi` / `AsyncTransitGatewayRouteTableApi` | 5 | [map/operations/transit_gateway_route_table_api.md](map/operations/transit_gateway_route_table_api.md) |
| `client.transit_gateway_route_table_announcement_api` | `TransitGatewayRouteTableAnnouncementApi` / `AsyncTransitGatewayRouteTableAnnouncementApi` | 3 | [map/operations/transit_gateway_route_table_announcement_api.md](map/operations/transit_gateway_route_table_announcement_api.md) |
| `client.transit_gateway_route_table_propagation_api` | `TransitGatewayRouteTablePropagationApi` / `AsyncTransitGatewayRouteTablePropagationApi` | 3 | [map/operations/transit_gateway_route_table_propagation_api.md](map/operations/transit_gateway_route_table_propagation_api.md) |
| `client.transit_gateway_vpc_attachment_api` | `TransitGatewayVpcAttachmentApi` / `AsyncTransitGatewayVpcAttachmentApi` | 6 | [map/operations/transit_gateway_vpc_attachment_api.md](map/operations/transit_gateway_vpc_attachment_api.md) |
| `client.verified_access_endpoint_api` | `VerifiedAccessEndpointApi` / `AsyncVerifiedAccessEndpointApi` | 4 | [map/operations/verified_access_endpoint_api.md](map/operations/verified_access_endpoint_api.md) |
| `client.verified_access_group_api` | `VerifiedAccessGroupApi` / `AsyncVerifiedAccessGroupApi` | 4 | [map/operations/verified_access_group_api.md](map/operations/verified_access_group_api.md) |
| `client.verified_access_instance_api` | `VerifiedAccessInstanceApi` / `AsyncVerifiedAccessInstanceApi` | 4 | [map/operations/verified_access_instance_api.md](map/operations/verified_access_instance_api.md) |
| `client.verified_access_trust_provider_api` | `VerifiedAccessTrustProviderApi` / `AsyncVerifiedAccessTrustProviderApi` | 6 | [map/operations/verified_access_trust_provider_api.md](map/operations/verified_access_trust_provider_api.md) |
| `client.volume_api` | `VolumeApi` / `AsyncVolumeApi` | 9 | [map/operations/volume_api.md](map/operations/volume_api.md) |
| `client.vpc_api` | `VpcApi` / `AsyncVpcApi` | 3 | [map/operations/vpc_api.md](map/operations/vpc_api.md) |
| `client.vpc_block_public_access_exclusion_api` | `VpcBlockPublicAccessExclusionApi` / `AsyncVpcBlockPublicAccessExclusionApi` | 4 | [map/operations/vpc_block_public_access_exclusion_api.md](map/operations/vpc_block_public_access_exclusion_api.md) |
| `client.vpc_classic_link_api` | `VpcClassicLinkApi` / `AsyncVpcClassicLinkApi` | 3 | [map/operations/vpc_classic_link_api.md](map/operations/vpc_classic_link_api.md) |
| `client.vpc_classic_link_dns_support` | `VpcClassicLinkDnsSupport` / `AsyncVpcClassicLinkDnsSupport` | 3 | [map/operations/vpc_classic_link_dns_support.md](map/operations/vpc_classic_link_dns_support.md) |
| `client.vpc_encryption_control_api` | `VpcEncryptionControlApi` / `AsyncVpcEncryptionControlApi` | 4 | [map/operations/vpc_encryption_control_api.md](map/operations/vpc_encryption_control_api.md) |
| `client.vpc_endpoint_api` | `VpcEndpointApi` / `AsyncVpcEndpointApi` | 4 | [map/operations/vpc_endpoint_api.md](map/operations/vpc_endpoint_api.md) |
| `client.vpc_endpoint_connection_api` | `VpcEndpointConnectionApi` / `AsyncVpcEndpointConnectionApi` | 3 | [map/operations/vpc_endpoint_connection_api.md](map/operations/vpc_endpoint_connection_api.md) |
| `client.vpc_endpoint_connection_notification` | `VpcEndpointConnectionNotification` / `AsyncVpcEndpointConnectionNotification` | 4 | [map/operations/vpc_endpoint_connection_notification.md](map/operations/vpc_endpoint_connection_notification.md) |
| `client.vpc_endpoint_service_configuration` | `VpcEndpointServiceConfiguration` / `AsyncVpcEndpointServiceConfiguration` | 4 | [map/operations/vpc_endpoint_service_configuration.md](map/operations/vpc_endpoint_service_configuration.md) |
| `client.vpc_peering_connection_api` | `VpcPeeringConnectionApi` / `AsyncVpcPeeringConnectionApi` | 5 | [map/operations/vpc_peering_connection_api.md](map/operations/vpc_peering_connection_api.md) |
| `client.vpn_concentrator_api` | `VpnConcentratorApi` / `AsyncVpnConcentratorApi` | 3 | [map/operations/vpn_concentrator_api.md](map/operations/vpn_concentrator_api.md) |
| `client.vpn_connection_api` | `VpnConnectionApi` / `AsyncVpnConnectionApi` | 4 | [map/operations/vpn_connection_api.md](map/operations/vpn_connection_api.md) |
| `client.vpn_gateway_api` | `VpnGatewayApi` / `AsyncVpnGatewayApi` | 5 | [map/operations/vpn_gateway_api.md](map/operations/vpn_gateway_api.md) |

---

## Models — where they live, how to build them

**Shapes live only in the source.** Every module under `amazon_ec2/models/` declares one type plus its input companion, and every module under `amazon_ec2/errors/` one alias plus the mapper that builds it; no two share a name. Take a type's module from the operation's **Type sources** table. When no retrieved chunk names it, the module is the type name in snake_case under the kind's directory below (`AcceleratorCount` ↔ `accelerator_count.py`; an error alias drops its `Body` suffix: `SendSshPublicKeyErrorBody` ↔ `send_ssh_public_key_error.py`). Never grep for a type.

| Group | Count | Directory (module = `<type_name>.py`) |
| --- | --- | --- |
| Models (`SdkBaseModel` pydantic classes) | 3406 | `amazon_ec2/models/` |
| Enums (`Enum` over `str`) — Python member names + wire values | 880 | `amazon_ec2/models/enums/` |
| Error aliases (one per Case A operation) | 2 | `amazon_ec2/errors/` |

Conventions: a model is a `SdkBaseModel` (pydantic) class; a field whose wire name differs from its Python name carries it as `Field(alias=…)` (`min` ↔ `"Min"`) — read the alias off the field rather than deriving it. An omittable field is annotated `Optional[T]` and defaults to `UNSET`, and one that may also be explicitly null is `OptionalNullable[T]`; both come from `core` and neither is `typing.Optional` — there is no `None` arm unless the spec declared the property nullable, so passing `None` to the first is a type error rather than a value that serializes.

Every model and enum also has an **input companion**, exported beside it from the same package (`AcceleratorCount` ↔ `AcceleratorCountDict`). Wherever a signature names the companion you may pass either the model instance or a plain dict with the same keys, whichever reads better at the call site. An enum is a real `Enum` subclass over `str`; its companion is spelled `<Name>OrStr` or `<Name>OrInt` (`AcceleratorManufacturer` ↔ `AcceleratorManufacturerOrStr`) and additionally accepts a wire value this SDK version does not know.

Import paths by content type (`from <package> import <Name>`):

| Contents | Import from |
| --- | --- |
| Client (root) | `amazon_ec2` |
| Operation controllers | `amazon_ec2.apis` |
| Models | `amazon_ec2.models` |
| Enums | `amazon_ec2.models.enums` |
| Error aliases | `amazon_ec2.errors` |
| Core runtime (`SdkError`, `ApiError`, `ApiResult`, `RawError`, …) | `amazon_ec2.core` |

---

## Servers & auth

**API key (header `Authorization`).** Pass `sigv4="<api_key>"`, or a function returning it; sent as the `Authorization` request header. A function is called on every request (an `async def` on the async client) and must return the credential: one that returns `None` or an empty string raises `AuthSchemeError` before anything is sent, as an empty string passed directly does. Left unset in code, it is read from `AMAZON_EC2_SIGV4`.

Operation blocks name their scheme in an **Auth** bullet; an operation whose spec declares no scheme carries no such bullet.

- `AND` — every scheme listed must be configured for the call to succeed.
- `OR` — any one of the schemes listed can be used; the first one you configured is the one sent, in the order listed.

A credential an operation requires but you did not configure fails that call with `AuthSchemeError` before anything is sent, naming the missing keyword; it is never sent anonymously. A keyword left unset in code is read from its environment variables once, when the client is built; a blank variable counts as unset, and a credentials object is read only when every member it requires is set. A `401` to a token the SDK issued drops that token and re-sends the call once with a fresh one; a `401` to a Basic, bearer or API-key credential is returned as it is.

**One environment.** The spec declares a single environment, so no `environment` keyword exists and there is nothing to select.

**2 servers.** Base-URL templates and override points (`amazon_ec2/server/server_config.py`):

| Server | Base URL | Override point |
| --- | --- | --- |
| `default` | `https://ec2.{region}.amazonaws.com` | `{"default": {"base_url": …}}` |
| `secondary` | `https://ec2-instance-connect.{region}.amazonaws.com` | `{"secondary": {"base_url": …}}` |

`default` template variables: `{region}` defaults to `"us-east-1"` — override `{"default": {"region": …}}`.

`secondary` template variables: `{region}` defaults to `"us-east-1"` — override `{"secondary": {"region": …}}`.

Override any of these by passing `server_config=` a dict nested exactly as the columns above read — `{"default": {"base_url": …}}` — with each row's variables sitting beside its `base_url`.

