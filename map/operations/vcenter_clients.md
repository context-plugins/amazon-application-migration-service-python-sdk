<!-- Generated file — do not edit; regenerated with the SDK. -->

# VcenterClients — operations

Accessor: `client.vcenter_clients` · Source: `amazon_application_migration_service/apis/vcenter_clients.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vcenter_clients.describe_vcenter_clients

- **Route**: `GET /DescribeVcenterClients`
- **Auth**: `sigv4`
- **Signature**: `def describe_vcenter_clients(*, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `DescribeVcenterClientsResponse`
- **Returns (raw)**: `ApiResult[DescribeVcenterClientsResponse, DescribeVcenterClientsErrorBody]`
- **Error**: `DescribeVcenterClientsErrorBody` — **Case A (typed)**
- **Error arms**: `UninitializedAccountException` [400] · `ResourceNotFoundException` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeVcenterClientsResponse` | `amazon_application_migration_service/models/describe_vcenter_clients_response.py` |
| `DescribeVcenterClientsErrorBody` | `amazon_application_migration_service/errors/describe_vcenter_clients_error.py` |
| `UninitializedAccountException` | `amazon_application_migration_service/models/uninitialized_account_exception.py` |
| `ResourceNotFoundException` | `amazon_application_migration_service/models/resource_not_found_exception.py` |

