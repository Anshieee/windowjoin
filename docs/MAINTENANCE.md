# Maintenance and release procedure

## Keep the main branch usable

- The Check workflow runs on pushes, pull requests, manual dispatch and monthly.
  It builds a source distribution, builds a wheel from that source, installs
  outside the source tree and checks Linux and Windows. Linux also tests a new
  WebAssembly build and the checked-in browser binary.
- Review scheduled failures, new dependency releases and issues monthly.
  Reproduce reported defects with synthetic data, reduce them to a failing test
  and retain the seed. Use [private reporting](../SECURITY.md) for memory faults.
- For a compiler update, change both platform URLs and SHA-256 pins, rebuild
  the header and WebAssembly binary, and inspect ABI diffs and trap semantics.
  Recheck supported CPU features and wheel tags on clean machines. Keep the
  compiler release fixed when comparing algorithm revisions.
- Maintain the latest 0.6.x line. Use a patch for compatible fixes. For a
  changed tie rule, missing-value contract, ABI or required CPU, document
  migration and advance the minor version before 1.0.

## Performance changes

Run **Measure** with quick mode disabled and **Match rules** on the exact
revision under test. For exploratory changes, quick mode only runs the fresh
snapshot comparisons with Windowjoin, pandas and Polars. Update the prior
wheel checksum in `scripts/previous.sh` when changing the release baseline.
A semantic mismatch invalidates the timing. Inspect the first failing batch,
including its seed, and add a regression before rerunning. Download all
artifacts into a clean staging directory. For each Measure artifact, merge
its raw, first and previous folders into the matching benchmark directories.
Check 93 primary, 132 fresh and 27 prior-version primary records. Stage
new data separately so versioned filenames from a previous run cannot leak
into the release. Keep the previous measurements in the previous tag. For Match
rules, take both current mode files and both previous mode files. Check
that each workflow's artifacts share a run ID and the same source revision.
Regenerate the four Markdown tables and site data with `python benchmarks/report.py`.
Review crossover counts, peak memory, any competitor wins, and release claims
against [the protocol](../benchmarks/README.md). Repeat noisy changes on
comparable hardware. Keep the previous version in Git history.

## Cut a release

1. Open an issue describing the observed behavior and acceptance criteria.
   Branch under the maintainer's GitHub handle and link the pull request
   with a closing reference to the issue. Update the native package,
   Python module, pyproject, benchmark metadata, website version and wheel URLs.
   Update tests, README, changelog and any compatibility notes.
2. Follow the [build steps](../README.md#build-and-test). Test empty, null,
   duplicate, overflow, unsorted, skew and multi-reader cases. Verify complete
   and partial rounds, shuffled visits, nonuniform counts, rejected inputs
   and the extended directory limit. Verify serial/parallel index equivalence,
   missing visits across worker boundaries, and the 64-visit cap. Check all
   three WebAssembly demos and the live star link. Rebuild
   `site/windowjoin.wasm` and smoke-test the playground and chart on phone
   and desktop widths, including reduced motion.
3. Open a pull request against main from the maintainer branch. Include
   before-and-after costs, limitations and links to the measurement runs.
   Merge through GitHub after all required reviews and checks pass. Never
   push release changes directly to main. Wait for green Linux and Windows
   Check jobs on the merged SHA. From those artifacts take one sdist and both
   wheels. Inspect the wheel contents and test installation from outside the
   checkout. Collect the packages using `gh run download RUN_ID -D work/ci`
   followed by `python scripts/assemble.py work/ci work/release`. Use a new
   output directory. Exclude virtual environments, secrets, temporary files and logs.
4. Create a versioned GitHub release targeting that commit with both wheels,
   the sdist, the Blood package, the static site and a SHA-256 manifest.
   Verify each download against the manifest. Test the public install link.
   Update the project homepage only after production verification.
5. Deploy only through the Vercel browser. For a static upload, unpack the site
   archive and choose its files at the root, including the site-specific
   vercel.json. Select the existing **windowjoin** project for future releases.
   The repository's root config instead points to the site subdirectory.
   Check the production URL, duplicate match, exact exclusion, and dense chart.

## Roll back

If a build is unsafe, flag the affected version in the release notes and
security advisory, direct users to the previous verified tag and prepare a
patch. Preserve release history and do not replace existing binaries in place.
For the site, use the Windowjoin project's Vercel dashboard to promote the
last verified deployment or upload the previous site archive. Re-run the
production checks. A rollback must preserve the documented wheel names.
