# Study access and release checklist

The [register](data_sources.csv) separates candidate replication records,
package-level rights metadata, evidence from individual files and the route
tested for each study. The [study catalog](tasks.csv) identifies papers.
A file match establishes content identity. It does not establish permission
for redistribution, commercial benchmarking or disclosure to a hosted model.

| Route | Task IDs | What to expect |
| --- | --- | --- |
| Pinned download with all listed inputs | 002, 004, 005, 010, 011, 021, 023 | Included in `evaluate.py --automatic` |
| Pinned download with missing supplements | 020, 022, 024, 025, 026 | Supply missing files before a standard trial |
| Local source | 001, 003, 008, 009, 012–019, 028, 029 | Provide an authorized ZIP or extracted replication directory |
| Separate review | 006, 007, 027, 030 | Excluded by default. No automatic download |

## Specific restrictions and uncertainties

- **003** The local package has a CC BY-NC 4.0 notice. Review the scope and your use.
- **006** The data license in [the replication package](https://doi.org/10.3886/e237164v1)
  limits use to replicating that paper. Do not use for a general benchmark
  without separate authorization.
- **007 and 027** Review census and IPUMS provenance file by file.
  [IPUMS International](https://international.ipums.org/international/terms.shtml)
  prohibits redistribution of its microdata and requires individual access.
  A replication archive may contain upstream material outside the package license.
- **008** The local file named LICENSE.txt contains analysis commands. Confirm terms with the source.
- **012** The [Zenodo record](https://zenodo.org/records/16761386) reported restricted access during review.
- **025 and 030** Review newspaper and financial data contracts before using a model provider.

The `--include-reviewed` switch on the setup and launch commands is reserved
for users who have established the necessary permissions. It grants no rights.
A public record, a software license and the ability to download an archive
are insufficient evidence of permission to upload study material to an API.
Check storage, Docker caches, logs, derived files and model processing separately.
