# UnlimitedBD Video Revision Diff

Created and owned by Shoukhin.

Compare versioned scene and audio fingerprints to verify a requested targeted correction without silently replacing unaffected sections.

## Quick start

Python 3.10+; standard library only. Run the synthetic example:

```sh
python tool.py example.json
python -m unittest -v
```

## Example input

```json
{
  "before": [
    {
      "id": "intro",
      "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
    },
    {
      "id": "body",
      "sha256": "bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"
    }
  ],
  "after": [
    {
      "id": "intro",
      "sha256": "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
    },
    {
      "id": "body",
      "sha256": "cccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc"
    }
  ],
  "expected_changes": [
    "body"
  ]
}
```

The JSON output is advisory; exit code 0 means the input was processed, not that the audit approved release. Evaluate the reported decision explicitly. Exit code 2 means invalid input.

## Scope and limitations

Compares caller-supplied digests of stable segments. Does not compute media fingerprints, prove perceptual equality or guarantee artistic improvement.

This standalone original community implementation has no production credentials, external API calls or private deployment data. It does not certify the private production system. All example identifiers and digests are synthetic.

## Search topics

#VideoEditing #RevisionControl #QualityControl #MediaAudit #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
