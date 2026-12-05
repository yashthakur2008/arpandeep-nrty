# Recomputed evidence exports

These are offline analyses of existing saved records, not new experiments. Generated with:

```sh
python3 -m loki.agentic.analysis results/agentic_sweep_api.json --policies strict strict_hatch --format json
python3 -m loki.agentic.analysis results/agentic_sweep_api.json results/agentic_ablation.json results/agentic_sweep_gpt41mini_t1.json --policies strict strict_hatch --format json
```

For publication, only `sources[].path` was converted from an absolute local path to a repository-relative path. Source hashes, configurations, counts, and statistics are unchanged. `fisher_p` is the trial-level descriptive test, not a replacement for repeated-cell analysis. The paper foregrounds paired sign tests: main 3/0/93 (p=1/8), pooled 11/0/133 (p=1/2048). Pooling is not independent replication and neither contrast isolates the authority clause from the changed header.
