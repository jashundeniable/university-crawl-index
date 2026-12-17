# Identity key

Decision: keep first-domain.

The audit’s current exposure stays the budget: 281 (2.7%) rows depend on list order, 129 (1.3%) would be fetched from the wrong host, and ox.ac.uk remains beside oxford.ac.uk. Overrides, not a new rule, absorb those until a later checkpoint. No crawl status exists yet, so this choice is reversible only by an explicit replacement checkpoint.

# Identity key

Decision: replace first-domain.

Not in this commit. 281 (2.7%) rows depend on list order and 129 (1.3%) would be fetched from the wrong host. The replacement is one later normalizer change, while no crawl status exists. ox.ac.uk and oxford.ac.uk stay visible until that checkpoint deliberately merges them.
