# AGENTS.md

## Contexto
Este é um projeto acadêmico simples da disciplina de Programação Web: um sistema web para cadastro e gerenciamento de dívidas de clientes.

## Regra principal: simplicidade
- Antes de alterar qualquer coisa, leia o código existente e entenda sua estrutura, tecnologias e padrões.
- Mantenha o mesmo nível de complexidade do projeto. Prefira soluções pequenas, diretas e fáceis de explicar em sala.
- Reutilize funções, componentes, arquivos e dependências existentes sempre que possível.
- Não introduza arquitetura elaborada, abstrações genéricas, padrões de projeto, bibliotecas ou ferramentas novas sem necessidade real.
- Não reescreva partes que já funcionam nem faça refatorações fora do escopo da tarefa.
- Faça a menor alteração que resolva o problema e preserve o comportamento existente.
- Escreva código legível, com nomes claros e comentários apenas quando forem úteis.

## Requisitos do trabalho
- Gerenciar registros de dívidas com **inserção (POST)**, **listagem (GET)** e **exclusão (DELETE)**. Não é necessário implementar atualização (PUT/PATCH).
- Campos obrigatórios: nome, CPF e e-mail do cliente; valor da dívida; descrição/objeto da dívida; situação (`Pendente` ou `Pago`).
- Campos opcionais: CEP, número do imóvel, complemento, número do processo judicial e comprovante em PDF.
- O cliente web deve acessar e enviar dados ao servidor exclusivamente por serviços web, com requisições assíncronas e respostas de dados em JSON.
- Dados lidos devem ser guardados no `localStorage`; quando o servidor não responder, usar os dados locais como cache.
- O servidor deve persistir os registros em armazenamento secundário (arquivo ou banco de dados, conforme a implementação existente).
- Validar os campos obrigatórios tanto no cliente quanto no servidor.
- Manter cliente web e servidor HTTP como projetos separados.

## Como trabalhar neste repositório
1. Inspecione os arquivos relevantes antes de propor uma solução. O código existente é a referência para estilo e organização.
2. Identifique o fluxo atual entre interface, API, armazenamento e cache antes de modificá-lo.
3. Implemente somente o que foi solicitado, respeitando os requisitos do trabalho.
4. Prefira mensagens de erro simples e compreensíveis; trate falhas de rede sem impedir o uso do cache disponível.
5. Evite criar arquivos, camadas, configurações e dependências que não sejam necessários.
6. Se houver várias soluções, escolha a mais simples que funcione com a estrutura atual.
7. Ao finalizar, confira os fluxos afetados e informe brevemente o que mudou e como testar.

## Evitar
- Autenticação, autorização, dashboards, filtros avançados, paginação e outras funcionalidades não solicitadas.
- Docker, microsserviços, filas, ORM ou infraestrutura adicional apenas por preferência técnica.
- Testes ou documentação excessivos para mudanças pequenas; faça verificações proporcionais à alteração.
- Alterações em massa, renomeações e reorganizações sem relação direta com a tarefa.

## Critério de conclusão
A solução deve atender ao enunciado, funcionar com as tecnologias já adotadas e ser simples o suficiente para um estudante entender, executar, demonstrar e explicar.
