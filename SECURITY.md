# Reporting issues

The latest 0.3.x release is the current maintenance line. Report a suspected
memory-safety issue privately through
[GitHub private vulnerability reporting](https://github.com/Bloodstride-Labs/windowjoin/security/advisories/new).
Include the release, OS, CPU, compiler or wheel, a minimal synthetic sample,
and the failing call. Avoid publishing private data or credentials.

The C ABI assumes valid, aligned, live buffers with disjoint writable ranges.
A false length or dangling pointer violates that contract. Use trusted native
callers. Check release checksums before installation and use the matching
platform wheel. The web demo runs the packaged kernel locally.
