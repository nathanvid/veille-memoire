---
type: notion
domaine: securite
statut: à explorer
tags: [linux, docker, noyau]
maj: 2026-12-24
---
# Isolation des conteneurs et failles du noyau

## En bref
Les conteneurs partagent le noyau de l'hôte : une faille du noyau peut traverser la cloison. Comme des appartements qui auraient tous la même serrure d'immeuble.

## Ce qu'il faut retenir
- Mettre à jour les images ne suffit pas : il faut mettre à jour le noyau de l'hôte, puis redémarrer.
- Dirty Wrap (CVE-2026-145930) : root local via le module `tls`, noyaux 4.20 et suivants. Corrigé en amont dans 6.1.195, 6.6.165, 6.12.122, 6.18.68 et 7.3.9.
- Au 22/12/2026 : Debian 12 et 13 corrigés, Ubuntu 20.04 à 26.10 encore marqués vulnérables.
- Parade : `install tls /bin/false` dans `/etc/modprobe.d/dirtywrap.conf`, puis `modprobe -r bonding tls`. À éviter avec du bonding ou une carte réseau qui dépend de `tls`.

## Exemples et cas d'usage
- Compiler Explorer (17 au 19/12/2026) : deux failles du noyau et des identifiants volés ; environ 1 200 $ de coût et deux jours de travail.
- Vérifier un VPS : `uname -r`, puis `lsmod | grep -w tls`.

## Pour un cours
Comparer machine virtuelle et conteneur à partir de cette faille : qui partage le noyau avec qui ?

## Liens
- [[bac-a-sable-agents]]
- [[supply-chain-ci]]
- [[contabo]]

## Historique
- 2026-12-24 : deux façons de ne plus partager directement le noyau de l'hôte, Firecracker et gVisor ([E2B](https://e2b.dev/resources/firecracker-vs-gvisor-for-ai-agent-sandboxes))
- 2026-12-23 : Dirty Wrap utilisée contre Compiler Explorer, Ubuntu sans correctif ([post-mortem](https://www.patreon.com/mattgodbolt/posts/postmortem-on-12-178783593), [Ubuntu](https://ubuntu.com/security/CVE-2026-145930))
- 2026-12-18 : divulgation de Dirty Wrap ([Developpez.com](https://linux.developpez.com/actu/390253/La-vulnerabilite-Dirty-Wrap-de-type-0-day-dans-le-module-TLS-kTLS-de-Linux-permet-une-elevation-de-privileges-sur-tous-les-noyaux-de-la-version-4-20-2018-a-la-version-7-4-rc6/))
