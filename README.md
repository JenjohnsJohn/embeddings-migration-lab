# embeddings-migration-lab

Audit vector coverage before switching an embedding index.

## Run and test

Use a clean checkout. CI runs the same commands.

```sh
python -m unittest -v
```

## Example

Run `audit({"a","b"}, {"a":[0,1]}, 2)` to find missing b. The baseline checks two identifiers and one vector locally. Retry missing and malformed rows before cutover.

## Limitations

Checks shape and finite coordinates only. Separately measure retrieval quality, model identity and index freshness. No hosted embedding calls.

[Contribute](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)
