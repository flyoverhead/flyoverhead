# Aleksandr Letunov

**Platform Engineering Lead · IaC, DevSecOps & AI for infrastructure.** I build the platform other
engineers ship on, make it secure by default, and make it work with AI agents.

- **Platform.** Largest contributor to an organisation-wide IaC platform behind ~680 repositories:
  21 GitLab CI/CD components I created, 18 containerised CI execution environments, ~25
  config-driven Terraform modules, ~80 Ansible roles (~47 with Molecule tests), golden images, and
  ~20,000 lines of Go tooling. A shared CI base image cut builds from ~15–20 min to ~7–10 min.
- **Security by default.** Rolling out least-privilege CI identity in HashiCorp Vault: short-lived
  per-role tokens and read-only twins for merge-request runs, proven by a deny-matrix harness.
  Images, Helm charts and GitOps artifacts are signed with cosign through Vault transit, with SBOMs.
- **AI-operable infrastructure.** I built my team's Claude Code plugin marketplace (13 plugins,
  81 eval suites gating every release), including security plugins that reproduce CI scanners
  locally and fix Vulnerability Report findings, and drove a shared knowledge corpus that lets
  agents work to our conventions. Terraform modules now take days instead of weeks. In the open,
  [devops-plugins](https://github.com/flyoverhead/devops-plugins) ships 22 plugins (42 skills,
  21 agents, 113 evals) for Ansible, Terraform and Go work and evidence-driven security review.

## Public work

| Repository | What | Release | CI |
|---|---|---|---|
| [docker](https://github.com/flyoverhead/docker) | Ansible collection for Docker services: xray, sing-box, Caddy, Prometheus, Grafana, Pi-hole and more | [![release](https://img.shields.io/github/v/tag/flyoverhead/docker?sort=semver&label=&color=blue)](https://github.com/flyoverhead/docker/releases) | [![ci](https://github.com/flyoverhead/docker/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/flyoverhead/docker/actions/workflows/ci.yml) |
| [server](https://github.com/flyoverhead/server) | Ansible collection for server baseline: SSH, firewall, systemd, fail2ban | [![release](https://img.shields.io/github/v/tag/flyoverhead/server?sort=semver&label=&color=blue)](https://github.com/flyoverhead/server/releases) | [![ci](https://github.com/flyoverhead/server/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/flyoverhead/server/actions/workflows/ci.yml) |
| [k3s](https://github.com/flyoverhead/k3s) | Ansible collection for k3s clusters | [![release](https://img.shields.io/github/v/tag/flyoverhead/k3s?sort=semver&label=&color=blue)](https://github.com/flyoverhead/k3s/releases) | [![ci](https://github.com/flyoverhead/k3s/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/flyoverhead/k3s/actions/workflows/ci.yml) |
| [hosting](https://github.com/flyoverhead/hosting) | Ansible collection that creates and destroys VPS through provider APIs | [![release](https://img.shields.io/github/v/tag/flyoverhead/hosting?sort=semver&label=&color=blue)](https://github.com/flyoverhead/hosting/releases) | [![ci](https://github.com/flyoverhead/hosting/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/flyoverhead/hosting/actions/workflows/ci.yml) |
| [macos](https://github.com/flyoverhead/macos) | Workstation as code, including Claude Code configuration | [![release](https://img.shields.io/github/v/tag/flyoverhead/macos?sort=semver&label=&color=blue)](https://github.com/flyoverhead/macos/releases) | [![ci](https://github.com/flyoverhead/macos/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/flyoverhead/macos/actions/workflows/ci.yml) |
| [keenetic](https://github.com/flyoverhead/keenetic) | Ansible role for Keenetic routers: Entware packages, xray TPROXY, PXE | [![release](https://img.shields.io/github/v/tag/flyoverhead/keenetic?sort=semver&label=&color=blue)](https://github.com/flyoverhead/keenetic/releases) | [![ci](https://github.com/flyoverhead/keenetic/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/flyoverhead/keenetic/actions/workflows/ci.yml) |
| [ansible-openwrt](https://github.com/flyoverhead/ansible-openwrt) | Ansible collection for OpenWrt: network, wireless, mesh, WireGuard, policy routing | [![release](https://img.shields.io/github/v/tag/flyoverhead/ansible-openwrt?sort=semver&label=&color=blue)](https://github.com/flyoverhead/ansible-openwrt/releases) | [![ci](https://github.com/flyoverhead/ansible-openwrt/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/flyoverhead/ansible-openwrt/actions/workflows/ci.yml) |
| [terraform-proxmox-compute](https://github.com/flyoverhead/terraform-proxmox-compute) | Config-driven Terraform module for Proxmox VE | — | — |
| [devops-plugins](https://github.com/flyoverhead/devops-plugins) | Claude Code plugin marketplace: Ansible, Terraform and Go authoring; differential review, false-positive triage, variant analysis, Semgrep rules, regression hunting and proven bug patches | — | — |
| [video-summary](https://github.com/flyoverhead/video-summary) | Claude Code plugin with agents that turns camera footage into a summary video | — | — |
| [flyoverhead.github.io](https://github.com/flyoverhead/flyoverhead.github.io) | Personal site (Astro) | — | [![deploy](https://github.com/flyoverhead/flyoverhead.github.io/actions/workflows/deploy.yml/badge.svg?branch=main)](https://github.com/flyoverhead/flyoverhead.github.io/actions/workflows/deploy.yml) |

## Latest releases

<!-- RELEASES:START -->
| Date | Project | Release | Highlights |
|---|---|---|---|
| 2026-12-11 | [hosting](https://github.com/flyoverhead/hosting) | [1.0.5](https://github.com/flyoverhead/hosting/releases/tag/1.0.5) | Molecule scenarios for every role (`extensions/molecule/`), run in GitHub Actions on the `ubuntu-24.04` runner |
| 2026-12-11 | [keenetic](https://github.com/flyoverhead/keenetic) | [1.1.3](https://github.com/flyoverhead/keenetic/releases/tag/1.1.3) | Molecule scenarios `base`, `xray` and `pxe`, run in GitHub Actions on the `ubuntu-24.04-arm` runner |
| 2026-12-11 | [macos](https://github.com/flyoverhead/macos) | [3.0.4](https://github.com/flyoverhead/macos/releases/tag/3.0.4) | Molecule scenarios for every role (`extensions/molecule/`), run in GitHub Actions on the `macos-15` and… |
| 2026-12-11 | [k3s](https://github.com/flyoverhead/k3s) | [3.1.0](https://github.com/flyoverhead/k3s/releases/tag/3.1.0) | Molecule scenarios (`extensions/molecule/`), run in GitHub Actions |
| 2026-12-11 | [docker](https://github.com/flyoverhead/docker) | [2.9.0](https://github.com/flyoverhead/docker/releases/tag/2.9.0) | Molecule scenarios for every role (`extensions/molecule/`), run in GitHub Actions |
| 2026-12-11 | [server](https://github.com/flyoverhead/server) | [4.2.0](https://github.com/flyoverhead/server/releases/tag/4.2.0) | Molecule scenarios for every role (`extensions/molecule/`), run in GitHub Actions on Debian 12, Debian 13… |
<!-- RELEASES:END -->

## Languages

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/languages-dark.svg">
  <img alt="Most used languages across public repositories" src="assets/languages-light.svg">
</picture>

<sub>Public, non-fork repositories pushed in the last year; share blends code size and repository count. Releases and languages refresh daily.</sub>

Stack: Terraform / OpenTofu · Ansible · Kubernetes · Helm · Flux · GitLab CI · HashiCorp Vault ·
cosign · Go · Python · OpenStack · VMware · AWS · Prometheus / Grafana · Semgrep / CodeQL · Claude Code · MCP

[flyoverhead.github.io](https://flyoverhead.github.io) ·
[LinkedIn](https://www.linkedin.com/in/aleksandr-letunov-89427314b/)
