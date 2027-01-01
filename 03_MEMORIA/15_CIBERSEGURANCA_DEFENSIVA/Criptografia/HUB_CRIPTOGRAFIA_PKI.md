---
tipo: hub
area: ciberseguranca
dominio: "20_CIBERSEGURANCA_DEFENSIVA_TI_OT"
status: rascunho
fonte:
  - "estrutura geral criada em 2027-01-01 (tx_20270101_073059_a778ca); sem conteúdo técnico próprio"
confianca: baixa
criado: 2027-01-01
atualizado: 2027-01-01
tags:
  - central_tecnica
  - hub
  - ciberseguranca
  - estrutura_geral_2027
origem: "Segundo_Cerebro/02_WIKI/20_CENTRAL_TECNICA/20_CIBERSEGURANCA_DEFENSIVA_TI_OT/CRIPTOGRAFIA_PKI/HUB_CRIPTOGRAFIA_PKI.md"
migrado_em: 2027-01-01
maturidade: a_classificar
---

# Criptografia, certificados e PKI

> [!info] Hub de navegação da Central técnica · **rascunho** · criado em 2027-01-01.
> Organiza o assunto e aponta para as notas canônicas. **Não é documentação técnica validada**: fatos técnicos valem só onde houver fonte, nas notas linkadas.

**Caminho:** [[Início]] › [[CENTRAL_TECNICA|Central técnica]] › [[HUB_CIBERSEGURANCA]] › Criptografia, certificados e PKI

## Escopo
Fundamentos de criptografia aplicada: TLS, certificados X.509, PKI, SSH, assinatura e hash, VPN (WireGuard/IPsec), segurança de OPC UA e MQTT com TLS. Sem armazenar chaves no cofre.

## Subtemas a desenvolver
- hash, simétrica e assimétrica
- TLS e certificados X.509
- SSH e chaves
- VPN (WireGuard, IPsec, OpenVPN)
- segurança em OPC UA e MQTT

## Relações com outros temas
- Pai: [[HUB_CIBERSEGURANCA]]
- [[HUB_CONTROLE_DE_ACESSO]]
- [[HUB_VPN_FIREWALL]]
- [[HUB_OPC_UA]]
- [[HUB_MQTT]]

## O que já existe no cofre
- [[FICHA_REPO_OPEN62541]] (achada por busca de texto; relevância revisada em 2027-01-01: trecho confere com o assunto)
- [[FICHA_REPO_SUBSTATION_SBG]] (achada por busca de texto; relevância revisada em 2027-01-01: trecho confere com o assunto)
- [[FICHA_REPO_OPENPDC]] (achada por busca de texto; relevância revisada em 2027-01-01: trecho confere com o assunto)

## Fontes
- **Presentes no cofre:** nenhuma específica.
- **Pendentes:** documentação oficial do fabricante/projeto a fornecer e ingerir. Ver [[FILA_DE_INGESTAO]] e [[CATALOGO_FONTES_E_DOCUMENTACAO]].

## Lacunas
- Sem material próprio sobre criptografia no cofre. Regra do cofre: chaves e certificados privados nunca são guardados aqui (.gitignore bloqueia *.key, *.pem, *.pfx).

## Classificação de validação
- Esta página: estrutura de navegação, **sem conteúdo técnico validado** (confiança baixa).
- O texto de escopo descreve o assunto em termos gerais; nada aqui foi verificado em equipamento ou manual.
