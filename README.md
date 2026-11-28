# Wikidata identifier claim audit

This offline tool audits documented wikidata-identifier claims against Python source calls. It reads root README prose and Markdown under docs, excluding fenced blocks. Inline code counts.

## Usage

```sh
wikidata-validation-claim-audit audit [repo] --fail-on high --json
python3 -m wikidata_validation_claim_audit audit . --verbose
```

Use `--ignore PREFIX` repeatedly to skip path prefixes. The default threshold is high; medium can also be selected. Exit status 0 indicates a pass, 2 indicates a finding at the threshold, and 1 indicates a usage or I/O error.

## Findings

```
documented-wikidata-validation-claim-false
documented-no-wikidata-validation-claim-false
```

A positive claim without production evidence is high severity, or medium when evidence appears only in tests. A negative claim contradicted by production evidence is high severity. Source files are parsed statically and never executed.

## Matched phrases

```
validate wikidata
validates wikidata
validating wikidata
wikidata validation
wikidata validations
wikidata validator
wikidata validation check
wikidata check
check wikidata
verify wikidata
wikidata verification
wikidata is valid
wikidata is invalid
valid wikidata
invalid wikidata
wikidata validity
wikidata format validation
validate wikidata format
wikidata length validation
wikidata character validation
is valid wikidata
is wikidata valid
wikidata validation library
wikidata validation function
wikidata validation tool
checks wikidata
checking wikidata
verifies wikidata
verifying wikidata
validate wikidata id
validates wikidata id
validating wikidata id
wikidata id validation
wikidata id validations
wikidata id validator
wikidata id validation check
wikidata id check
check wikidata id
verify wikidata id
wikidata id verification
wikidata id is valid
wikidata id is invalid
valid wikidata id
invalid wikidata id
wikidata id validity
wikidata id format validation
validate wikidata id format
is valid wikidata id
is wikidata id valid
wikidata id validation library
no wikidata validation
does not validate wikidata
no wikidata validator
no wikidata validation check
does not support wikidata validation
without wikidata validation
wikidata validation not supported
wikidata validation not available
cannot validate wikidata
cannot check wikidata
does not check wikidata
no wikidata check
does not verify wikidata
no wikidata verification
wikidata validation not implemented
does not validate wikidata format
no wikidata id validation
does not validate wikidata id
no wikidata id validator
wikidata id validation not supported
cannot validate wikidata id
does not verify wikidata id
no wikidata id verification
wikidata id validation not implemented
```

```
wikidata
wikidata id
wikidata.org
www.wikidata.org
identifier
digits
prefix
suffix
```

## Phrase hazards

```
validate wikidata
```

The bare phrase above can describe a manual runbook step.

```
wikidata validation
```

The bare phrase above can describe a roadmap feature.

```
wikidata validator
```

The bare phrase above can describe a hosted web page.

```
wikidata check
```

The bare phrase above can describe a field-presence lint rule.

```
check wikidata
```

The bare phrase above can describe a manual runbook step.

```
verify wikidata
```

The bare phrase above can describe a visual account confirmation.

```
wikidata validation check
```

The bare phrase above can describe a field-presence check.

```
valid wikidata
```

The bare phrase above can appear as example output.

```
wikidata is valid
```

The bare phrase above can appear as example error text.

```
wikidata is invalid
```

The bare phrase above can name a configuration flag or column.

```
wikidata validity
```

The bare phrase above can describe a format without code.

```
wikidata format validation
```

The bare phrase above can describe a shape-only check.

```
validate wikidata format
```

The bare phrase above can name a specification section.

```
validate wikidata id
```

The bare phrase above can describe a manual runbook step.

```
wikidata id validation
```

The bare phrase above can describe a manual runbook step.

```
check wikidata id
```

The bare phrase above can describe a manual runbook step.

```
verify wikidata id
```

The bare phrase above can name a specification section.

```
wikidata id check
```

The bare phrase above can name a reference-data checklist item.

```
wikidata id validation check
```

The bare phrase above can describe a result from an external platform.

```
wikidata id validator
```

The bare phrase above alone names a string without judging it.

```
wikidata
```

The bare phrase above alone does not claim a judgement.

```
wikidata id
```

The bare phrase above alone does not claim a judgement.

```
wikidata.org
```

The bare phrase above alone does not claim a judgement.

```
www.wikidata.org
```

The bare phrase above alone does not claim a judgement.

```
identifier
```

The bare phrase above alone does not claim a judgement.

```
digits
```

The bare phrase above alone does not claim a judgement.

```
prefix
```

The bare phrase above alone does not claim a judgement.

```
suffix
```

The bare phrase above alone does not claim a judgement.

## Limitations

A conversion call builds a resolver address and never judges a string.

A network fetch asks a service for a record and never judges a string.

A direct pattern match is a shape check, not a library judgement.

A Handle call judges a wider namespace and is not recognised.

A DOI call judges a digital object identifier string and is not recognised.

An arXiv call judges a preprint identifier string and is not recognised.

A PMID call judges a bare integer string and is not recognised.

The validators package does not provide the relevant route.

The stdnum package does not provide the relevant route.

Strings, comments, imports and bare references do not establish a call.

Syntax errors prevent source evidence.

Calls split across modules do not combine into evidence.

A subprocess invocation does not count.

Roadmap, changelog and TODO prose can produce claims without implemented code.

The library does not establish registration of any string.

There is no check digit, so a mistyped digit still passes the shape check.

Lowercase letters pass: q42 is accepted.

A trailing space fails the shape check.

A trailing newline passes the shape check.

An embedded newline fails the shape check.

A leading space fails the shape check.

A resolver form is accepted: https://www.wikidata.org/entity/Q42 is accepted.

A trailing slash fails: https://www.wikidata.org/entity/Q42/ is rejected.

An empty string fails the shape check.

A single-character slip in the digits still passes the shape check.

A conversion call raises an error on invalid input instead of judging it.

Non-string input raises TypeError instead of judging.

Only Q identifiers pass: P31 is rejected.

A wiki page address is rejected: https://www.wikidata.org/wiki/Q42 is rejected.

An address without www is rejected: https://wikidata.org/entity/Q42 is rejected.

A bare number is rejected: 42 is rejected.

A trailing query string fails: Q42?foo=1 is rejected.

A prefixed form is accepted: wikidata:Q42 is accepted.

Q0 is accepted although no such item exists.

A trailing tab fails the shape check.

## Differentiation

fetching a Wikidata item over the network (the record-lookup family).

reading a Wikidata ID out of text or a document (the extraction family).

checking whether a fetched Wikidata item matches an entity schema (the entity-schema family).

checking whether a string is a well-formed ror string (the ror family).

checking whether a string is a well-formed digital object identifier string (the doi family).

checking whether a string is a well-formed handle-system string (the handle family).

checking whether a string is a well-formed archival resource key (the ark family).

checking whether a string is a well-formed uniform resource name (the urn family).

checking whether a string is a well-formed preprint identifier string (the arxiv family).

checking whether a string is a well-formed bare decimal integer string (the pmid family).

checking whether a string is a well-formed PubMed Central ID string (the pmcid family).

checking whether a string is a well-formed text-content string (the istc family).

checking whether a string is a well-formed science-resource string (the cstr family).

checking whether a string is a well-formed openalex string (the openalex family).

checking whether a string is a well-formed authority-file string (the viaf family).

checking whether a string is a well-formed authority record string (the gnd family).

checking whether a string is a well-formed archive string (the hal family).

checking whether a string is a well-formed software-heritage string (the swh family).

checking whether a string is a well-formed research-resource string (the rrid family).

checking whether a string is a well-formed six-letter classification string (the cfi family).

checking whether a creditor-reference string is well-formed (the creditor-reference family).

reading a classification string out of a document (the classification-code-extraction family).

looking a string up by its classification code (the classification-code-lookup family).

assigning a new classification code to a string (the classification-code-assignment family).

checking whether input is checked at all (the generic validation family).

checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the ISBN-validation family).

checking whether a serial number passes the ISSN check digit (the ISSN-validation family).

checking whether a bank account number passes the IBAN check digit (the IBAN-validation family).

checking whether a universally unique identifier string is well-formed (the UUID-validation family).

checking whether a version string is a well-formed semantic version (the semver-validation family).

checking whether a hardware address string is well-formed (the MAC-address-validation family).

checking whether a business identifier code string is well-formed (the BIC-validation family).

checking whether a cron-expression string is well-formed (the cron-expression-validation family).

turning a cron-expression string into a human-readable sentence (the cron-expression-description family).

checking whether anything runs on a schedule (the scheduled-execution family).

checking whether a date string is well-formed (the date-validation family).

checking whether a call times out (the timeout family).

checking whether a payment is processed (the payment-processing family).

reading a card number out of a document (the credit-card-extraction family).

checking whether a user is authenticated (the auth family).

hashing a password (the password-hashing family).

generating a password (the password-generation family).

encrypting a PDF (the PDF-encryption family).

sending an email (the email-sending family).

sending a text message (the SMS-sending family).

reading data out of a document (the document-extraction family).

scanning a barcode (the barcode-scanning family).

checking whether an email address is well-formed (the email-validation family).

checking whether a phone number is well-formed (the phone-validation family).

checking whether a password is strong (the password-strength family).

checking whether a document matches a JSON Schema (the JSON-Schema-validation family).

checking whether a card number is well-formed (the credit-card-validation family).

checking whether a domain name is well-formed (the domain-validation family).

checking whether a URL is well-formed (the URL-validation family).

checking whether an IP address is well-formed (the IP-validation family).

parsing JSON (the JSON-parsing family).

matching a regular expression (the regex family).

parsing a URL (the URL-parsing family).

fetching a URL (the URL-fetching family).

resolving a domain name (the DNS family).

generating a barcode (the barcode-generation family).

reading an account number out of a document (the account-extraction family).

reading a vehicle identification number out of a document (the VIN-extraction family).

decoding a vehicle identification number (the VIN-decoding family).

looking up a vehicle identification number's history (the VIN-history-lookup family).

checking whether a hex color string is well-formed (the hex-color-validation family).

checking whether a researcher identifier string is well-formed (the ORCID-validation family).

checking whether a name identifier string is well-formed (the ISNI-validation family).

checking whether a chemical registry number string is well-formed (the CASRN-validation family).

checking whether a stock-exchange identifier string is well-formed (the SEDOL-validation family).

checking whether a securities identifier string is well-formed (the ISIN-validation family).

looking up a securities identifier's record (the ISIN-record-query family).

reading a securities identifier out of a document (the ISIN-extraction family).

checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a Wikidata ID).

checking whether a device identifier string is well-formed (the IMEI-validation family).

checking whether a mobile equipment identifier string is well-formed (the MEID-validation family).

checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family).

checking whether a music number string is well-formed (the ISMN-validation family).

checking whether an audiovisual number string is well-formed (the ISAN-validation family).

checking whether a release identifier string is well-formed (the GRid-validation family).

checking whether a barcode number string is well-formed (the EAN-validation family).

checking whether a serial number string is well-formed (the generic-serial-number family).

checking whether a financial instrument identifier string is well-formed (the FIGI-validation family).

looking up a financial instrument identifier's record (the FIGI-record-query family).

reading a financial instrument identifier out of a document (the FIGI-extraction family).

checking whether a recording code string is well-formed (the ISRC-validation family).

checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family).

checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family).

checking whether a Tron address string is well-formed (the Tron-address-validation family).

checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family).

checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family).

checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family).

checking whether a transaction hash string is well-formed (the transaction-hash-validation family).

checking whether a private key string is well-formed (the private-key- validation family).

looking up a balance or transactions on a block explorer (the block-explorer family).

generating an address (the address-generation family).

reading an address out of a document (the address-extraction family).

confirming receipt of a payment (the payment-receipt family).

reading a spreadsheet (the spreadsheet-reading family).

generating a spreadsheet (the spreadsheet-generation family).

reading a Word document (the Word-reading family).

generating a Word document (the Word-generation family).

reading a presentation (the presentation-reading family).

generating a presentation (the presentation-generation family).

extracting text from a PDF (the PDF-extraction family).

generating a PDF (the PDF-generation family).

merging PDFs (the PDF-merging family).

splitting a PDF (the PDF-splitting family).

rotating a PDF (the PDF-rotation family).

filling a PDF form (the PDF-form-filling family).

watermarking a PDF (the PDF-watermarking family).

redacting a PDF (the PDF-redaction family).

compressing a PDF (the PDF-compression family).

annotating a PDF (the PDF-annotation family).

checking whether a container number string is well-formed (the container-number-validation family).

checking whether a library identifier string is well-formed (the ISIL-validation family).

checking whether a ship number string is well-formed (the IMO-validation family).

checking whether a subscriber identity string is well-formed (the IMSI-validation family).

checking whether a tax identifier string is well-formed (the VATIN-validation family).

checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family).

checking whether a classification string is well-formed (the classification-validation family).

checking whether a six-character classification string is well-formed (the CFI-validation family).
