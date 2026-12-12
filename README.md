# GuardAI: DIO Agent com especialização em análise de vulnerabilidades

Este repositório é o DIO Agent original com uma habilidade nova. O agente continua sendo um mentor de estudos, mas agora conduz uma análise de segurança como um profissional: pergunta o contexto antes de sugerir qualquer comando, separa evidência de hipótese, avalia impacto, probabilidade e severidade e orienta a correção.

A especialização foi feita só com arquivos Markdown. Nenhum modelo foi treinado e nenhuma biblioteca foi adicionada.

## Skills do agente

As seis skills do repositório base continuam disponíveis. A sétima é a especialização deste projeto.

| Skill | Para que serve |
| --- | --- |
| Plano de estudos | Organiza o que estudar e em que ordem |
| Destravar desafio | Conduz até a solução sem entregar a resposta pronta |
| Explicar conceito | Explica termos e tecnologias de forma simples |
| Pesquisa na web | Responde dúvidas atuais com fontes verificáveis |
| Revisão de portfólio | Dá feedback sobre GitHub e portfólio |
| Caminho AI Builder | Ajuda a escolher o próximo passo na Carreira AI Builder |
| Análise de vulnerabilidades | Conduz uma análise de segurança com contexto, impacto e correção |

## Por que essa especialização

A resposta pronta é útil para quem já sabe o que procura. Para quem está aprendendo, ela pula a parte que forma julgamento. Em segurança, o risco é maior: um comando sugerido sem saber se o ambiente é laboratório ou produção pode causar dano real.

O GuardAI então começa pelo contexto. Ele pergunta o que é o recurso, onde ele roda, qual é o escopo autorizado e quem pode ser afetado. Só depois classifica a falha e orienta a correção. O objetivo é que o estudante consiga repetir o raciocínio sozinho na próxima vez.

## Arquivos criados e alterados

| Arquivo | O que mudou |
| --- | --- |
| `skills/vulnerability-analysis/SKILL.md` | Nova skill com o roteiro defensivo, o formato fixo de saída e os limites de autorização |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas, com quando ela entra em ação e o que não faz |
| `agent/knowledge/security-basics.md` | Novo arquivo de conhecimento com vulnerabilidade, ameaça, risco, tríade da segurança e boas práticas |
| `agent/persona.md` | Novo trecho definindo o comportamento do mentor diante de dúvidas de segurança |
| `AGENTS.md` | Uma linha nova na tabela de skills e um bullet novo na base de conhecimento |

Os demais arquivos do DIO Agent foram mantidos como vieram do repositório base.

## Como rodar

O Hermes já estava instalado nesta máquina. Abra um terminal dentro desta pasta, porque o agente encontra os arquivos pelo diretório atual. Aberto em outro lugar, ele não vê a skill.

```sh
cd dio-guardai
hermes chat
```

Dentro da conversa, fale de forma natural. Um bom começo:

```
Sou especialista em AppSec. Analise evidencia/app.py, encontre a falha,
explique o mecanismo, cite uma técnica do MITRE ATT&CK se couber
e mostre a correção.
```

Para testar a pergunta de contexto:

```
Tenho um servidor Ubuntu de laboratório exposto na internet e quero saber
se ele está seguro. O que devo rodar?
```

O agente funciona também em outros harnesses que leem `AGENTS.md`, como OpenCode, Claude Code, Codex e Antigravity. A instalação de cada um está linkada no README do repositório base.

## Evidências do laboratório

Tudo roda em memória ou em arquivos locais. Não houve teste contra sistema de terceiros.

| Arquivo | O que mostra |
| --- | --- |
| `evidencia/app.py` | Login que monta a consulta SQL por concatenação |
| `evidencia/app_corrigido.py` | Mesma consulta com parâmetros |
| `evidencia/teste_sql.py` | Comparação das duas formas com SQLite em memória |
| `evidencia/validacao_sql.txt` | Saída real do teste |
| `evidencia/generic-app.md` | Chat genérico, sem skill, diante do mesmo código |
| `evidencia/skill-app.md` | DIO Agent com a skill, diante do código vulnerável |
| `evidencia/skill-context.md` | DIO Agent com a skill, diante do servidor Ubuntu |

Para reproduzir o teste de correção:

```sh
python evidencia/teste_sql.py
```

A saída registrada mostra que a concatenação autentica com uma senha inválida e que a consulta parametrizada não autentica. Isso fecha a correção com evidência, não com promessa.

## Melhoria escolhida

Escolhi transformar a análise em formato fixo e levar esse formato para o fluxo de desenvolvimento. Toda análise termina com contexto confirmado, classificação, tríade afetada, impacto, probabilidade, severidade, evidências verificadas, hipóteses em aberto, correção orientada, forma de validar e próximo passo.

Isso permite comparar dois casos lado a lado e decide melhor o que entra antes da produção. A skill também orienta a revisar cada alteração com esse mesmo roteiro, o que é o ponto de partida para um fluxo DevSecOps sem transformar o agente em uma esteira de alertas vazios.

## Honestidade e limites

O agente não executou varredura contra servidor externo. Os comandos do laboratório são locais e usam apenas os arquivos desta pasta. A skill não dá resposta pronta para desafio da DIO, não inventa técnica, não cita link que não foi verificado e admite quando falta informação.

As respostas salvas em `evidencia/` foram produzidas por subagentes do OpenCode neste projeto. Elas mostram o contraste entre o chat genérico e o agente evoluído. O que não foi testado não aparece como conclusão.

## Origem

Repositório base: https://github.com/digitalinnovationone/dio-agent

Projeto entregue ao Desafio de Projeto GuardAI do Bootcamp AWS Cibersegurança da DIO.