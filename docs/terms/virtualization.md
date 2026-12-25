---
tags: [Reference, Capacity, Workspaces]
defines: [physical host, virtual machine, VM, hypervisor, container, container image, kernel]
---

# Physical hosts, virtual machines and containers

> <span data-search-exclude>**AI-generated** · Edits welcome. [Edit this page on GitHub](https://github.com/guykisel/game-production-engineering/edit/main/docs/terms/virtualization.md)</span>

A **physical host** is the machine providing processors, memory and storage. The **kernel** is the part of an operating system that manages resources for running programs.

- A **virtual machine (VM)** has virtual hardware and runs its own operating system kernel. A **hypervisor** manages access to the underlying hardware.
- A conventional Linux **container** runs isolated [processes](execution.md) that share a Linux kernel with their host. That host can itself be a VM.
- A **container image** supplies files and defaults for starting a container. Starting two containers from one image doesn’t give them the same mounted files, environment or resource limits.

## One machine, four workers

Suppose four jobs each run in a fresh container on one VM. All four write to the same mounted output directory. One job can accidentally package the files another job produced. Restarting a container doesn’t empty a shared directory outside it.

The jobs may also share a disk and compete for [CPU time and RAM](resources.md). A limit can keep one container from using all available resources, but it doesn’t add capacity to the host.

Before comparing a local build with CI, identify the image version, the files attached at startup, the tools selected and the resource limits. For [P4 workspaces](p4-sync.md), check whether the server’s sync record outlived the disk.

[Fresh worker versus clean workspace](clean.md) · [Worker image upgrades](../game/worker-images.md)

## References

- [Docker: Containers, images and virtual machines](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/)
- [Docker: Runtime resource constraints](https://docs.docker.com/engine/containers/resource_constraints/)
- [Kubernetes: Physical, virtualized and container deployments](https://kubernetes.io/docs/concepts/overview/)
