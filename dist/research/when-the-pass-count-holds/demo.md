---
title: "Did the same tests pass?"
description: "Compare individual test results in two SWE-CI examples. Learn what a rising pass count can tell you about an agent’s code changes."
canonical: "https://sciencetostartup.com/research/when-the-pass-count-holds/demo/"
url: "https://sciencetostartup.com/research/when-the-pass-count-holds/demo/"
last-updated: "2026-12-26"
---

# Did the same tests pass?

Long-horizon coding / SWE-CI



A coding agent makes a change. Before you sign off, decide what the test report actually proves.

 The exercises require JavaScript. The source records and paper links work without it.

Amaranth / Claude Opus 4.6

Step 02**595**passes

Step 03**595**passes

Both steps ran the same 744 tests. Each recorded 149 failures.

1. 55900
2. 59501
3. 59502
4. 59503
5. 59604

The pass count never fell during this run.

Your call

## Did every test that passed at step 02 still pass at step 03?

**Check the evidence and report hashes**

These are selected examples from the [SWE-CI trajectory archive](https://huggingface.co/datasets/skylenage-ai/SWE-CI-trajectory/tree/8069ce71b2b39bcdc89b57449602bee6b0461277/SWECIv1_iflow_TDD) released by SKYLENAGE-AI. The examples use the iFlow TDD runs. The skip is an invented teaching example.

[Chen et al., section 4.3](https://arxiv.org/pdf/2603.03823v4#page=7) describe regression at the individual test level. The [public summary function](https://github.com/SKYLENAGE-AI/SWE-CI/blob/b2a0620f0168a5a89681be7919a98d9a49ab22af/src/swe_ci/benchmark/summarize.py#L47-L113) checks whether the capped pass count falls. The released reports let us compare the same test across steps. A failed call alone cannot tell us whether a code edit, timing or another factor caused it.

To verify the examples, compute SHA-256 on the original bytes at `<model>/<task>/Iter_<step>/test_report.json` in each archive. Join on the complete pytest node ID. Check the test files for changes. For the losses shown here, setup and teardown passed, the test call failed and the reference version passed the test.

### Amaranth

`amaranth-lang__amaranth__46e0a0__a4402b`

claude-opus-4.6 · 02
0f1bea1e73eb629187f7afc1e14884ec998811e7759508de745ce9b6cc50039e
 claude-opus-4.6 · 03
4bc1b306b9961309a4bcc0f4990a72a6c643ce8f59eaabba7d9f21856411a4df
 claude-opus-4.6 · 04
7270a9a82b9eb1fdd69f6503f71aa1737dd74103dd9bac1c7901a65002215722

### Bake

`ebodshojaei__bake__cbb2b0__144d85`

glm-5.1 · 00
8e7df305752671772d4d289d369cedc91f9058e9b6b8c42e4ed4d7031c7c7a3c
 glm-5.1 · 19
b0b388b2c95825e724515bcaa145d8b61819eee97cfcf7f7c3ac23d46e74f901
 glm-5.1 · 20
756f8ecbb8290220797e0887691b5101010a20d7fa49d0cb8f217151da6d9bee
 qwen3.7-max · 00
f217252bdfa80cbe3b7e1a0b30cf944095b3c626f534a6a7e6f19d536ab5c6a8
 qwen3.7-max · 19
06013c0a8bc99527d26e8cae9613dc7b7d42be596fd87f92c3f6fd5e472c1a87
 qwen3.7-max · 20
bbda75ee0baf1b59eb45a1b6918a7f1996f74b0a7a5a001e111d7f4064f73d05

Across 345 runs · SWE-CI

## Where would you look first?

Amaranth's two totals matched. Suppose you checked only those moments. How many of the runs with a loss could you spot?

 Compare reports   Leave out the Bake repository

Here a loss means the same test passed and then failed on the next attempt under the [paper’s matching rules](https://sciencetostartup.com/research/when-the-pass-count-holds/). Each run counts once, even if several tests failed. Some adjacent reports had different test lists and could not establish a loss.

This comparison uses the released reports and assumes you notice every qualifying loss in the steps you review. It tells us what was visible in hindsight. We did not measure reviewer time or defects prevented.
