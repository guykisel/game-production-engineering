---
tags: [Reference, Content, Delivery]
defines: [archive, compression, decompression, lossless compression, checksum, file hash]
---

# Archives, compression and file checks

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/archives.md)</span>

An **archive** groups files and information about them into one file. **Compression** encodes data to use less space. These are separate operations. A ZIP archive can contain files stored without compression alongside compressed ones.

**Decompression** recovers data from the compressed representation. With **lossless compression**, decompressing restores the original bytes. That guarantee starts at the input to the compressor. If a content build reduced a texture’s resolution first, unpacking the result won’t restore the original painting.

## Same files, different download

Suppose two builds contain the same sound files in a different order. One archive also records different modification times. Their archive bytes can differ even when every extracted sound is identical.

A **checksum** is a value calculated from data to help detect changes. A **file hash** is the result of a hash function applied to the file’s bytes. Compare values produced with the same method and over the same data. Different values establish a difference, not its cause. A matching value alone doesn’t establish who published a file.

| Question | What to compare |
| --- | --- |
| Did the download change in transit? | The downloaded file against a trusted expected value for that exact archive. |
| Did any sound change? | The lists of paths and the individual extracted files. |
| Did players receive a larger patch? | The actual [update download](downloads.md) for the same starting version. |

[Patch size](../patch-size.md) · [Reproducible builds](../concepts/reproducibility.md) · [Artifact origin](../concepts/provenance.md)

## References

- [Python zipfile: Compression methods and member metadata](https://docs.python.org/3/library/zipfile.html)
- [GNU Coreutils: File checksums](https://www.gnu.org/software/coreutils/manual/html_node/cksum-invocation.html)
- [Microsoft: Get-FileHash](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/get-filehash)
