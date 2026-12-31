# Benchmark evidence checklist

| Question | What to record | Common mistake |
|---|---|---|
| Who sees what? | Agent inputs, hidden oracle, reference access | Treating evaluator labels as input |
| What is compared? | Task, workflow, state, region, component or attribute | Equating workflow counts with state coverage |
| How is it aligned? | Key, ordering constraints, fallback and rejection | Using a scored attribute to decide which cases to exclude |
| Which failures count? | Missing item, unreachable state, recording loss, ambiguous pair | Treating capture errors as model failures |
| How is it scored? | Raw observation, threshold, weights and denominator | Comparing a conditional average to a joint success rate |
| What was validated? | Raters, sampling, agreement, sample size and unit | Using model rank agreement as per-example validation |

## Worked example

Suppose a workflow opens a dialog. A system draws the dialog in the wrong corner. Another system never opens it. Both may fail a joint test. A diagnostic report should retain the difference between failing to reach the state and rendering it incorrectly.

For a fair visual comparison, report the number of matched states and repeat the comparison on the common subset. If one model reaches only easy states, its conditional average can be misleading. Report an overall zero-filled metric only when the task defines missing states as failures. Coverage times conditional quality equals that overall mean only under compatible weighting and denominators.

## Writing pattern

“The protocols both exercise user actions. One records only terminal states, while the other samples intermediate states. A terminal score cannot establish whether the intermediate dialog matched the reference. We therefore compare both protocols on the same annotated workflows.”

This example is illustrative. Replace each premise with verified evidence before using it in a paper.
