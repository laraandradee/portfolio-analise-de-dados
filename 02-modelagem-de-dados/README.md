# Modelagem de dados

## Modelo entidade-relacionamento: venda de ingressos para eventos

Disciplina: Banco de Dados. Entidades: Cliente, Ingresso, Evento, Local e Tipos Artísticos, com cardinalidades, atributo composto (moradia), multivalorado (telefone) e derivado (valor total).

![Modelo ER](modelo-er-eventos.png)

## Esquema estrela: e-commerce

Disciplina: Fundamentos de Big Data. Tabela de fatos de vendas e cinco dimensões (cliente, produto, tempo, promoção e condição de pagamento).

![Esquema estrela](esquema-estrela-ecommerce.png)

Os diagramas descrevem estruturas, sem dados de pessoas. Numa implementação, os atributos pessoais (CPF, endereço, telefone) exigiriam minimização e controle de acesso (Lei n.º 13.709/2018, art. 6.º; Regulamento (UE) 2016/679, art. 5.º).

---

**English:** an entity-relationship model for event ticketing and a star schema for e-commerce sales (one fact table, five dimensions).
