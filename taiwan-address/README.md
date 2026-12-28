# Taiwan address translation examples

Translate Chinese-language Taiwan addresses into structured English. Useful for preparing international shipping records and organizing address columns for human review.

- [RapidAPI playground](https://rapidapi.com/RichardLin/api/taiwan-address-to-english-translator-postal-code/playground/Translate%20an%20address%20into%20English)
- [Public Postman collection](https://www.postman.com/rlstudio80-7996092/taiwan-address-api/collection/bh6uw8k/taiwan-address-to-english-translator-postal-code)

This tool provides a three-digit postal hint, not a full six-digit postcode or evidence of address existence/deliverability. Review every translation; warnings, unparsed text, errors, and missing expected fields are reasons to investigate. Keep original postal codes and input addresses unchanged.

## Quick start (no key, account, network, or dependencies)

From this folder, run either command:

```sh
python3 translate.py
node translate.mjs
```

Both use the saved documented response for 台北市大安區金山南路二段55號 and return a separate review classification. The example is copied from the provider's publicly documented Postman response, not from a new live request. No customer addresses are present.

## Optional single-call demonstration (live)

Only after checking your current RapidAPI subscription, remaining quota, fees, privacy and provider terms, set RAPIDAPI_KEY in your local environment without committing it. Then run one of these commands, **not both**:

```sh
python3 translate.py --live
# OR
node translate.mjs --live
```

Live mode calls exactly the documented public sample address once, via GET /v1/translate on the marketplace host. No batching, retries, redirects or pagination. A request may be counted or charged even if it times out. The scripts do not establish remaining quota or guarantee free usage. Inspect errors before considering another manual run. A missing credential or invalid flag stops execution. These examples have been tested locally with mocks; the live integration and output have not been newly tested.

Never send real customer records unless you have an appropriate legal basis, security and privacy controls, and understand marketplace/provider handling and logging.

## Tests

```sh
python3 -m unittest discover -s tests
node --test tests/translate.test.mjs
```

Tests use offline fixtures and mocked HTTP transports, including 429 and malformed/partial response cases; they do not consume API quota.

The OpenAPI file describes only the publicly documented single-address endpoint, not all product features. See the marketplace for current terms, subscription plans and parameters.
