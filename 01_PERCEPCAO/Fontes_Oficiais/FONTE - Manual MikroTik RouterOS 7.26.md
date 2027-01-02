---
tipo: fonte
status: vigente
origem: "https://manual.mikrotik.com/llms.txt (manual oficial RouterOS 7.26)"
ingerido_em: 2026-12-28
ingerido_por: CLAUDE
confiabilidade: alta
confianca: alta
atualizado: 2027-01-01
tags:
  - fonte
  - mikrotik
  - routeros
migrado_em: 2027-01-01
maturidade: a_classificar
---

# FONTE - Manual MikroTik RouterOS 7.26

Cópia local de páginas do **manual oficial** da MikroTik (site `manual.mikrotik.com`, versão 7.26), baixadas em Markdown (gravadas com extensão `.txt` para o Obsidian não indexar os links relativos do site) em 2026-12-28 21:04 (Brasília). Originais imutáveis em `06_BIBLIOTECA/01_MANUAIS_TECNICOS/MIKROTIK/ROUTEROS_7_26/`, com `MANIFESTO_SHA256.txt` e o índice oficial completo (`_INDICE_OFICIAL_llms.txt`, que lista todas as páginas do manual para baixar outras quando preciso).

> [!note] Local anterior: `01_BRUTO/02_MANUAIS/MIKROTIK_ROUTEROS_7_26/` (até 2027-01-01). A pasta foi movida inteira, sem alterar conteúdo; os 31 hashes do `MANIFESTO_SHA256.txt` (caminhos relativos) conferem no local novo. Origem e destino de cada arquivo: `09_SISTEMA/ROLLBACK_SC40/tx_20270101_100155_821918/manifesto_lote.json`.

## Páginas baixadas
- Primeiros passos: First Time Configuration, Manual Network Setup, Securing your router, Default configurations, Configuration Management, Backup.
- CHR (máquina virtual): Installation, Hyper-V, Proxmox VE, Licensing.
- Rede: Basic VLAN switching, Bridge VLAN Table, DHCP, DHCP server, NAT, Filter, Building Advanced Firewall, PPPoE, WireGuard.
- Gerência: Services, MAC server, Neighbor Discovery, User, Console.
- Referência da CLI: system/identity, system/clock, tool/mac-server, tool/mac-server/mac-winbox, ip/neighbor/discovery-settings.

## Navegação por capítulo (arquivos locais)
Os nomes dos arquivos seguem a árvore do manual oficial (`capítulo__seção__página.txt`). Abrir pelo Explorador ou editor de texto; o Obsidian não indexa `.txt`.

| Capítulo do manual | Arquivos |
|---|---|
| Getting started — primeiros passos | `getting-started__first-time-configuration.txt` · `getting-started__manual-network-setup.txt` · `getting-started__securing-your-router.txt` |
| Getting started — Configuration Management | `getting-started__configuration-management.txt` · `getting-started__configuration-management__backup.txt` · `getting-started__configuration-management__default-configurations.txt` |
| Getting started — instalação CHR | `getting-started__installation-and-upgrade__install__chr-installation.txt` · `getting-started__installation-and-upgrade__install__chr-installation__hyperv.txt` · `getting-started__installation-and-upgrade__install__chr-installation__proxmox.txt` |
| Getting started — licenciamento CHR | `getting-started__routeros-licensing__chr.txt` · `getting-started__routeros-licensing__chr__chr-licensing.txt` |
| Management tools | `management-tools__console.txt` · `management-tools__mac-server.txt` |
| System information and utilities | `system-information-and-utilities__services.txt` · `system-information-and-utilities__neighbor-discovery.txt` |
| Authentication, Authorization, Accounting | `authentication-authorization-accounting__user.txt` |
| Bridging and switching | `bridging-and-switching__user-guides__basic-vlan-switching.txt` · `bridging-and-switching__user-guides__bridge-vlan-table.txt` |
| Network management (DHCP) | `network-management__dhcp.txt` · `network-management__dhcp__server.txt` |
| Firewall and QoS | `firewall-and-quality-of-service__firewall__filter.txt` · `firewall-and-quality-of-service__firewall__nat.txt` · `firewall-and-quality-of-service__user-guides__building-advanced-firewall.txt` |
| Virtual private networks | `virtual-private-networks__pppoe.txt` · `virtual-private-networks__wireguard.txt` |
| CLI reference | `cli-reference__system__identity.txt` · `cli-reference__system__clock.txt` · `cli-reference__tool__mac-server.txt` · `cli-reference__tool__mac-server__mac-winbox.txt` · `cli-reference__ip__neighbor__discovery-settings.txt` |
| Índice oficial completo | `_INDICE_OFICIAL_llms.txt` |

## Pontos-chave
- Sem configuração padrão, o roteador não tem bridge, IP, DHCP nem firewall: deixe o cabo de internet desligado até configurar o firewall (Manual Network Setup).
- Proteção: trocar/remover `admin`, desativar serviços sem TLS (telnet, ftp, www, api), restringir `available-from`, limitar MAC server e Neighbor Discovery (Securing your router).
- Safe Mode (`Ctrl+X`) desfaz as mudanças se a sessão cair (Console).
- CHR gratuito: sem prazo, **1 Mbit/s por interface** no envio; teste de 60 dias dos níveis pagos (CHR Licensing). No Hyper-V, só VM de **Geração 1**, imagem VHDX no controlador IDE (CHR Hyper-V).

## Usada em
- [[RECEITA - MikroTik RouterOS 7 roteador de escritório do zero]]
- PLANO_LAB_MIKROTIK_CHR (cofre antigo, não migrado: `04_SAIDA/EP_LAB_MIKROTIK_CHR_20261228/PLANO_LAB_MIKROTIK_CHR.md`)
- [[HUB_ROUTEROS]]
