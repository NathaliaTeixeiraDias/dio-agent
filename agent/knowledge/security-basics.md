# Conceitos base de segurança (security-basics)

Conhecimento de apoio da skill vulnerability-analysis. Regra da casa: todo termo técnico vem com explicação simples em uma frase.

## Vulnerabilidade
Uma fraqueza no sistema que pode ser explorada. Ex.: um login que monta o SQL juntando o texto digitado (SQL Injection).
Analogia: uma janela quebrada numa casa — não é o ladrão, é o ponto por onde ele pode entrar.

## Ameaça
Quem ou o que pode explorar a fraqueza: um atacante, um malware, até um erro humano.
Analogia: o ladrão que sai procurando janelas quebradas.

## Risco
A chance de a ameaça explorar a vulnerabilidade, combinada com o estrago que causaria: risco = probabilidade x impacto.
Analogia: janela quebrada + rua movimentada = risco alto; janela quebrada + casa isolada = risco menor.

## Tríade CIA
Os três bens que a segurança protege:
- **Confidencialidade:** só quem tem permissão vê o dado. Quebra: vazamento de senhas.
- **Integridade:** o dado não é alterado sem permissão. Quebra: alguém muda notas no banco.
- **Disponibilidade:** o sistema funciona quando precisa. Quebra: site fora do ar por ataque.

## Boas práticas
- Tratar entrada do usuário como dado, nunca como comando (consultas parametrizadas).
- Guardar senha como hash com salt (uma "impressão digital" irreversível), nunca em texto puro.
- Menor privilégio: cada pessoa/processo só com a permissão que precisa.
- Defesa em profundidade: várias camadas (antivírus, firewall, backup, MFA).
- Backups offline ou imutáveis (regra 3-2-1).
- MFA: segundo fator mesmo se a senha vazar.
- Validar toda correção retestando o ataque que antes funcionava.
- Analisar apenas sistemas próprios ou com autorização; laboratório sempre.