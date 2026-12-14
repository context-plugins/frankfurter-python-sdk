<!-- Generated file — do not edit; regenerated with the SDK. -->

# Client — operations

Accessor: `client` · Source: `frankfurter_api/client.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.get_currencies

- **Route**: `GET /currencies`
- **Signature**: `def get_currencies(*, scope: ScopeOrStr | None = None, providers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `scope` — query · `providers` — query
- **Returns (parsed)**: `list[Currency]`
- **Returns (raw)**: `ApiResult[list[Currency], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ScopeOrStr` | `frankfurter_api/models/enums/scope.py` |
| `Currency` | `frankfurter_api/models/currency.py` |

### client.get_currency

- **Route**: `GET /currency/{code}`
- **Signature**: `def get_currency(code: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `code`
- **Params**: `code` — path
- **Returns (parsed)**: `CurrencyDetail`
- **Returns (raw)**: `ApiResult[CurrencyDetail, GetCurrencyErrorBody]`
- **Error**: `GetCurrencyErrorBody` — **Case A (typed)**
- **Error arms**: `NotFoundModel` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CurrencyDetail` | `frankfurter_api/models/currency_detail.py` |
| `GetCurrencyErrorBody` | `frankfurter_api/errors/get_currency_error.py` |
| `NotFoundModel` | `frankfurter_api/models/not_found_model.py` |

### client.get_providers

- **Route**: `GET /providers`
- **Signature**: `def get_providers(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[Provider]`
- **Returns (raw)**: `ApiResult[list[Provider], RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `Provider` | `frankfurter_api/models/provider.py` |

### client.get_rate

- **Route**: `GET /rate/{base}/{quote}`
- **Signature**: `def get_rate(base: str, quote: str, *, date: Date | None = None, providers: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `base`, `quote`
- **Params**: `base` — path · `quote` — path · `date` — query · `providers` — query
- **Returns (parsed)**: `Rate`
- **Returns (raw)**: `ApiResult[Rate, GetRateErrorBody]`
- **Error**: `GetRateErrorBody` — **Case A (typed)**
- **Error arms**: `NotFoundModel` [404] · `UnprocessableEntityModel` [422] · `ServiceUnavailableModel` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Rate` | `frankfurter_api/models/rate.py` |
| `GetRateErrorBody` | `frankfurter_api/errors/get_rate_error.py` |
| `NotFoundModel` | `frankfurter_api/models/not_found_model.py` |
| `UnprocessableEntityModel` | `frankfurter_api/models/unprocessable_entity_model.py` |
| `ServiceUnavailableModel` | `frankfurter_api/models/service_unavailable_model.py` |

### client.get_rates

- **Route**: `GET /rates`
- **Signature**: `def get_rates(*, date: Date | None = None, from_: Date | None = None, to: Date | None = None, base: str | None = "EUR", quotes: str | None = None, providers: str | None = None, group: GroupOrStr | None = None, expand: ExpandOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `date` — query · `from_` — query `from` · `to` — query · `base` — query · `quotes` — query · `providers` — query · `group` — query · `expand` — query
- **Returns (parsed)**: `list[Rate]`
- **Returns (raw)**: `ApiResult[list[Rate], GetRatesErrorBody]`
- **Error**: `GetRatesErrorBody` — **Case A (typed)**
- **Error arms**: `NotFoundModel` [404] · `UnprocessableEntityModel` [422] · `ServiceUnavailableModel` [503] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupOrStr` | `frankfurter_api/models/enums/group.py` |
| `ExpandOrStr` | `frankfurter_api/models/enums/expand.py` |
| `Rate` | `frankfurter_api/models/rate.py` |
| `GetRatesErrorBody` | `frankfurter_api/errors/get_rates_error.py` |
| `NotFoundModel` | `frankfurter_api/models/not_found_model.py` |
| `UnprocessableEntityModel` | `frankfurter_api/models/unprocessable_entity_model.py` |
| `ServiceUnavailableModel` | `frankfurter_api/models/service_unavailable_model.py` |

