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
| [terraform-proxmox-compute](https://github.com/flyoverhead/terraform-proxmox-compute) | Config-driven Terraform module for Proxmox VE | [![release](https://img.shields.io/github/v/tag/flyoverhead/terraform-proxmox-compute?sort=semver&label=&color=blue)](https://github.com/flyoverhead/terraform-proxmox-compute/releases) | [![ci](https://github.com/flyoverhead/terraform-proxmox-compute/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/flyoverhead/terraform-proxmox-compute/actions/workflows/ci.yml) |
| [devops-plugins](https://github.com/flyoverhead/devops-plugins) | Claude Code plugin marketplace: Ansible, Terraform and Go authoring; differential review, false-positive triage, variant analysis, Semgrep rules, regression hunting and proven bug patches | [![release](https://img.shields.io/github/v/release/flyoverhead/devops-plugins?label=&color=blue)](https://github.com/flyoverhead/devops-plugins/releases) | [![ci](https://github.com/flyoverhead/devops-plugins/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/flyoverhead/devops-plugins/actions/workflows/ci.yml) |
| [video-summary](https://github.com/flyoverhead/video-summary) | Claude Code plugin with agents that turns camera footage into a summary video | [![release](https://img.shields.io/github/v/release/flyoverhead/video-summary?display_name=release&label=&color=blue)](https://github.com/flyoverhead/video-summary/releases) | [![ci](https://github.com/flyoverhead/video-summary/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/flyoverhead/video-summary/actions/workflows/ci.yml) |
| [flyoverhead.github.io](https://github.com/flyoverhead/flyoverhead.github.io) | Personal site (Astro) | — | [![deploy](https://github.com/flyoverhead/flyoverhead.github.io/actions/workflows/deploy.yml/badge.svg?branch=main)](https://github.com/flyoverhead/flyoverhead.github.io/actions/workflows/deploy.yml) |

## Languages

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/languages-dark.svg">
  <img alt="Most used languages across public repositories" src="assets/languages-light.svg">
</picture>

<sub>Public, non-fork repositories pushed in the last year; share blends code size and repository count. Refreshed daily.</sub>

Stack: Terraform / OpenTofu · Ansible · Kubernetes · Helm · Flux · GitLab CI · HashiCorp Vault ·
cosign · Go · Python · OpenStack · VMware · AWS · Prometheus / Grafana · Semgrep / CodeQL · Claude Code · MCP

[flyoverhead.github.io](https://flyoverhead.github.io) ·
[LinkedIn](https://www.linkedin.com/in/aleksandr-letunov-89427314b/)
