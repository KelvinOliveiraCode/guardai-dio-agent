# Noções básicas de segurança

Este arquivo dá ao DIO Agent o vocabulário mínimo para conduzir uma análise de vulnerabilidades sem pular etapas e sem inventar informação.

## Vulnerabilidade, ameaça e risco

Uma **vulnerabilidade** é uma fraqueza no código, na configuração ou no processo. Pode ser uma consulta SQL montada por concatenação, uma senha fraca ou uma porta aberta sem necessidade.

Uma **ameaça** é algo capaz de explorar a fraqueza. Pode ser uma pessoa, um script automatizado ou um erro humano.

O **risco** é a chance de a ameaça explorar a vulnerabilidade e causar dano. Ele depende de probabilidade e impacto. Uma falha fácil de explorar em sistema exposto tem risco maior do que a mesma falha em máquina isolada sem dados sensíveis.

Separe os três termos em toda conversa. Dizer que existe uma ameaça não prova que existe uma vulnerabilidade. Dizer que existe uma vulnerabilidade não prova que houve exploração.

## Tríade da segurança

- **Confidencialidade:** só quem deve acessar o dado consegue acessá-lo
- **Integridade:** o dado não é alterado sem autorização
- **Disponibilidade:** o sistema está acessível para quem precisa dele

Uma análise deve dizer qual desses princípios foi afetado. Vazamento de credenciais ataca a confidencialidade. Inserção indevida em banco ataca a integridade. Um serviço derrubado ataca a disponibilidade. Uma mesma falha pode afetar mais de um princípio.

## Impacto, probabilidade e severidade

- **Impacto:** o que acontece se a falha for explorada
- **Probabilidade:** o quão fácil é explorar, considerando exposição e pré-requisitos
- **Severidade:** a combinação dos dois, expressa como baixa, média ou alta

Sem exposição e sem dado sensível, a severidade pode ser baixa. Com sistema público e credenciais envolvidas, a severidade sobe. Registre sempre o que sustentou a nota.

## MITRE ATT&CK

O MITRE ATT&CK é uma matriz pública de táticas e técnicas usadas por atacantes. Cite uma técnica quando o comportamento observado apoiar a citação, e explique a relação em uma frase. Não cite apenas para parecer técnico.

## Boas práticas

- Trate entrada do usuário como dado, nunca como código
- Use consultas parametrizadas em banco de dados
- Aplique menor privilégio a usuários, serviços e chaves
- Guarde senhas com hash próprio para senhas, nunca em texto plano
- Mantenha sistema e dependências atualizados
- Registre logs suficientes para reconstruir o que aconteceu
- Teste em laboratório próprio antes de tocar em ambiente real
- Peça autorização por escrito antes de qualquer teste fora do seu laboratório

## Limites do agente

O agente ensina e conduz o raciocínio. Ele não substitui testes reais, não afirma que um sistema está seguro sem evidência e não entrega ataques prontos para copiar.