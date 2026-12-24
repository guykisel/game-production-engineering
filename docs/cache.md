# When is it safe to reuse an artifact?

<!-- AUTHOR NOTES · Practice · proposed, not copy
What has to be equivalent for the previous answer to remain valid?

- An input fingerprint is a claim about dependencies. Include relevant tool versions, target settings and generated inputs, not just the file that changed.
- Too broad an input set wastes compute. Too narrow can silently return the wrong output. Separate validity from transfer cost.
- Synthetic: An image change leaves audio untouched unless a shared generated manifest affects both. Changing only the target profile can invalidate the image without changing its bytes.
- Push back: A correct remote hit may be slower than cheap local work. A high hit rate alone can't establish either speed or correctness.
- Check: Sample expected hits and misses against independent builds, comparing meaningful output not incidental timestamps. Track download, unpack and recomputation separately.
- Figure idea: Small matrix: edit × expected rebuild. Include a config-only edit and a legitimate hit.

Source leads (verify before citing):
- Bazel · Remote caching: Action inputs, outputs and environment; sharing limitations.
  https://bazel.build/remote/caching
- Epic · Packaging your project (UE 5.9): Build, cook, stage, package and optional deployment; example vocabulary, not universal.
  https://dev.epicgames.com/documentation/en-us/unreal-engine/packaging-your-project
-->

## Related questions

- [Which work actually controls the finish time?](path.md)
- [When is a worker actually ready?](workspace.md)
- [Who checks the validator?](validation.md)
