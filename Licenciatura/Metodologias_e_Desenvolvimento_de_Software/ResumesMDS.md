# 1. Introdução: Engenharia de Software

A Engenharia de Software é uma disciplina essencial que trata do desenvolvimento de software de maneira profissional, focando-se em métodos, teorias e ferramentas para criar sistemas eficazes e sustentáveis. Com a crescente dependência global de soluções de software, a engenharia de software tornou-se crucial para economias modernas, dado o elevado custo do software e sua importância no controle de sistemas e infraestruturas.

### Custos e Manutenção

Os custos de software frequentemente superam os de hardware e, nos sistemas grandes, o custo de manutenção pode ultrapassar o de desenvolvimento inicial. Assim, a disciplina concentra-se em métodos que tornam o software escalável e fácil de manter, permitindo adaptações frequentes com custos reduzidos.

### Atributos de Qualidade do Software

Para garantir a longevidade e usabilidade, **o software deve:**
- Ser funcional e eficiente, com desempenho consistente.
- Facilitar a manutenção e adaptação a mudanças.
- Ser seguro, confiável e usável, além de aceitar facilmente integração com outros sistemas.

### Atividades Principais

As principais atividades da Engenharia de Software incluem:
1. **Especificação** - definição dos requisitos e restrições.
2. **Desenvolvimento** - design e implementação.
3. **Validação** - verificação de conformidade com os requisitos.
4. **Evolução** - adaptação do software conforme novas necessidades dos clientes ou mudanças de mercado.

### Desafios e Tendências Atuais

A diversidade de software, a necessidade de entregas rápidas e a busca por confiança são desafios contínuos. O impacto da Web e da computação em nuvem trouxe avanços na reutilização de software e desenvolvimento incremental, enquanto a ética na Engenharia de Software envolve responsabilidade profissional, como garantir a confidencialidade e direitos de propriedade.




---


# 3. Processos de Software

**Processos de Software** são conjuntos estruturados de atividades para desenvolver software, compostos por especificação, desenho e implementação, validação e evolução. Existem diferentes tipos de processos, como os baseados em planos (ex.: modelo Waterfall) e os processos ágeis.

1. **Modelo Waterfall**: Organiza o desenvolvimento em fases sequenciais (especificação dos requisitos, desenho do software, implementação, testes e manutenção). É útil para projetos com requisitos estáveis, mas pode ser inflexível face a alterações.

![ModeloWaterfall](https://github.com/user-attachments/assets/cfad6616-7d99-44fd-9dc1-2efd5de516fc)

   
2. **Modelo Incremental**: Especificação, desenvolvimento e validação ocorrem de forma intercalada. Oferece maior flexibilidade para incluir mudanças e permite a entrega rápida de partes do software. No entanto, pode degradar a estrutura do software ao longo dos incrementos.

![ModeloIncremental](https://github.com/user-attachments/assets/3d396ffb-cb53-4baa-bf58-bdff702ea784)


3. **Integração e Configuração**: Baseia-se na reutilização de componentes existentes, como bibliotecas ou sistemas standalone. A reutilização reduz custos e acelera a entrega, mas pode comprometer os requisitos do sistema final.

![Reutilização](https://github.com/user-attachments/assets/9410ea48-b533-44c7-8d9b-c19e50e1af7f)


### **Atividades Principais**:
- **Especificação de Software**: Define as funcionalidades e restrições do sistema, por meio da análise e validação dos requisitos.

![EspSoftware](https://github.com/user-attachments/assets/c2a16ef0-0d1a-4f87-b9ad-982670c2548f)


- **Desenho e Implementação**: Converte a especificação em software funcional, dividindo-se em desenho da arquitetura, da base de dados, dos interfaces e dos componentes.

![Desenho](https://github.com/user-attachments/assets/5d0de70a-1d15-48b0-89cf-c6636c7ebdef)

- **Validação de Software**: Verifica se o sistema cumpre os requisitos através de revisões e testes (desenvolvimento, sistema e aceitação).

- **Etapas dos testes de software**:

1. **Testes de Desenvolvimento ou Componentes**: Testam-se individualmente os componentes do sistema, que podem ser funções, objetos ou grupos de ambos. O objetivo é garantir que cada componente funcione corretamente de forma isolada.

2. **Testes de Sistema**: Nesta etapa, o sistema é testado como um todo, verificando se os componentes interagem corretamente entre si. O foco está nas property-string globais do sistema, como desempenho e integração.

3. **Testes de Aceitação**: São realizados com dados fornecidos pelos clientes, para garantir que o sistema final cumpre as necessidades e requisitos especificados. Esta é uma fase crítica, pois valida a entrega final perante os utilizadores.

![EtapasTestes](https://github.com/user-attachments/assets/2e80cb75-f5fc-4a07-8459-721cf0674b8e)
![EtapasTestes2](https://github.com/user-attachments/assets/0cbd5b2f-e027-4d93-9bdb-185efda69e62)


- **Evolução de Software**: Refere-se às adaptações necessárias para acompanhar mudanças nos requisitos e regras de negócio.


![Evolucao](https://github.com/user-attachments/assets/278bb5f5-c0c4-46d0-9e4e-0fc406986f87)


**Entrega Incremental**: Sistema é desenvolvido e entregue em partes, permitindo que os clientes recebam novas funcionalidades gradualmente, testando e fornecendo feedback contínuo.


![Incremental](https://github.com/user-attachments/assets/030b38a1-03da-4a93-be46-658382d6682a)





---



# 4. Engenharia de requisitos

### Engenharia de Requisitos: Definição e Objetivos

A Engenharia de Requisitos foca em definir e gerir o que o sistema de software deve fazer e as restrições operacionais. Esses requisitos podem ser abstratos, descrevendo funcionalidades de alto nível, ou detalhados, especificando funcionalidades e restrições específicas. O processo de engenharia de requisitos visa garantir que as necessidades dos clientes e stakeholders sejam bem definidas e compreendidas antes do desenvolvimento.

### Tipos de Requisitos

1. **Requisitos de Utilizador**: Apresentam descrições de alto nível sobre o que o sistema deve realizar. Escritos em linguagem natural, são voltados para o cliente.
2. **Requisitos de Sistema**: São descrições técnicas mais detalhadas, fundamentais para a equipa de desenvolvimento, definindo exatamente o que o sistema deve implementar.

#### Classificação
- **Requisitos Funcionais**: Descrevem serviços e funcionalidades que o sistema deve oferecer.
- **Requisitos Não Funcionais**: Estabelecem restrições, como desempenho, segurança, e requisitos de conformidade legal.

### Processo de Engenharia de Requisitos

O processo inclui as seguintes etapas:
- **Identificação e Análise**: Descoberta e análise dos requisitos com a participação de todos os stakeholders.
- **Especificação**: Escrita dos requisitos de forma compreensível para todos, usando linguagem natural e evitando ambiguidades.
- **Validação**: Verificação da validade, consistência e completude dos requisitos.
- **Gestão de Requisitos**: Atualização e adaptação contínua dos requisitos ao longo do desenvolvimento, com controle sobre alterações e dependências.

---

# 5. Use Cases - Introdução

### UML: Definição e Propósitos

- **UML** é uma linguagem gráfica padrão, utilizada para descrever e modelar sistemas de software através de notações visuais. Oferece um **meta-modelo único** e diversos diagramas para capturar diferentes aspetos de um sistema.

### Modos de Utilização da UML

1. **Sketch**: Usada como esboço, com diagramas simples para discutir ideias sem focar em detalhes do código.
2. **Blueprint**: Diagrama detalhado, descreve partes ou a totalidade do sistema.
3. **Linguagem de Programação**: Em abordagens como a Model Driven Architecture (MDA) e Executable UML, a UML serve para programar sistemas diretamente, gera código a partir dos modelos.

### Abordagens na Engenharia de Software

- **Forward Engineering**: Criação de diagramas antes do desenvolvimento, para planear o sistema.
- **Reverse Engineering**: Gerar diagramas a partir de código existente para documentação e análise.

### Tipos de Diagramas UML

A UML versão 2 define 13 tipos de diagramas, destacando-se:
- **Diagramas de Classes**: Representam a estrutura do sistema.
- **Use Cases**: Mostram interações dos utilizadores com o sistema.
- **Diagramas de Sequência e de Atividades**: Representam fluxos de trabalho e interação entre componentes.

### Aplicações na Documentação e Desenvolvimento

- No **Design**: Diagramas ajudam a modelar a estrutura e fluxo do sistema.
- Na **Documentação**: Complementam o código, proporcionando uma visão geral do sistema e dos ciclos de vida das classes.

### Considerações

A UML permite uma descrição completa de sistemas complexos, mas sua implementação pode variar conforme as necessidades do projeto.











---

# 6. Use Cases

1. **Definição e Propósito**:
   - **Casos de Uso** são utilizados para representar as funcionalidades de um sistema, onde ilustra como os utilizadores interagem com ele para atingir determinados objetivos.
   - Mostram cenários específicos de uso, como o exemplo de uma loja online onde o cliente seleciona produtos, insere informações de pagamento e confirma a compra.

2. **Elementos dos Use Cases**:
   - **Atores**: São os utilizadores ou outros sistemas que interagem com o sistema principal (ex.: cliente, gestor).
   - **Cenários**: Sequências de ações que levam a um resultado, podendo incluir variações (ex.: cliente habitual, cartão não autorizado).
   - **Extensões e Alternativas**: Condições alternativas ou falhas no cenário principal que resultam em fluxos alternativos.

3. **Estrutura e Identificação de Use Cases**:
   - Cada caso de uso deve responder a um objetivo específico do sistema e ser suficientemente detalhado para fornecer um resultado observável.
   - Métodos para identificar atores incluem identificar os beneficiários do sistema e aqueles que fornecem ou utilizam as informações do sistema.

4. **Diagramas de Use Case**:
   - Os diagramas visualizam as relações entre atores e casos de uso, ilustrando a fronteira do sistema e as interações externas.
   - Associações como `<<include>>` e `<<extend>>` indicam comportamentos comuns e variações opcionais nos casos de uso.

5. **Vantagens e Utilizações dos Use Cases**:
   - Facilitam o entendimento do sistema, apoiam na conceção da arquitetura e podem servir como base para testes.
   - Contribuem para manter um elevado nível de abstração no desenvolvimento, evitando descer para detalhes técnicos antes de tempo.

### Use Case, Exemplo:

Pretende-se desenvolver um sistema de informação de gestão para um grupo de
pizzarias que permita aos clientes efectuar encomendas na loja ou através da Internet.
Na loja, o cliente dirige-se ao empregado de balcão que introduz no sistema a
encomenda do cliente.

Caso a encomenda seja feita através da Internet o cliente terá que se identificar com
um nome e palavra chave (controle de acesso), e poderá usufruir de um desconto no
item, caso esteja em promoção; portanto o cliente deve neste caso ter-se registado
anteriormente. O sistema deve ainda permitir que o gestor da pizzaria efetue reservas
de mesa, verificando se este tem autorização para o efetuar. O mesmo deverá
acontecer para os restantes empregados.

![Atores](https://github.com/user-attachments/assets/0c2ebe16-d394-4d1f-9a29-6338d002c02a)
![UseCase](https://github.com/user-attachments/assets/585eeedc-76bb-4fcf-a8b0-1d17698755cd)

### Associações:

- **Relações entre:**
  - Atores e atores
  - Atores e Use Cases
  - Use Cases e Use Case

- **Uma associação entre um Ator e um Use Case**
  - Indica que há comunicação entre eles
  - Pode existir o envio/receção de mensagens

![UseCase2](https://github.com/user-attachments/assets/083c04b0-3135-4d20-ac62-8a04181d2b38)

![UseCase3](https://github.com/user-attachments/assets/5b9b527a-6045-4504-86e4-120004ebe4a7)

![UseCase4](https://github.com/user-attachments/assets/e3a283d6-d41d-400b-86da-a559d74fc029)

### Associações: Uses e Extends

- **"The UML User Guide"**
  - Um include (uses)... significa que o use case base, explicitamente incorpora o comportamento de outro use
case…
  - Usa-se um include... para evitar descrever o mesmo fluxo de eventos várias vezes, colocando o
comportamento comum num use case.
  - Um extends… significa que o use case base incorpora implicitamente o comportamento de outro use case…
  - Usa-se um extends... para modelar parte de um use case, que o utilizador pode ver como um
comportamento opcional. Desta forma, separa-se o comportamento opcional do comportamento “normal”.
  - Pode-se usar um extends... para modelar um fluxo separado que é executado apenas sob certas condições.
  - Por fim, usa-se um extends... para modelar vários fluxos que podem ser inseridos em vários pontos, geridos
explicitamente pela interação com um ator.


![UseCase5](https://github.com/user-attachments/assets/b2deeaba-ab3e-4f68-94be-4b1ce8de1d2b)

![image](https://github.com/user-attachments/assets/85dc9ccd-a02f-4e92-be5c-69955bf104d6)

![image](https://github.com/user-attachments/assets/59204f91-6e0b-4cb3-a2e5-fce6365316e3)


















---

# 6. Use Cases - Diagrama de Classes

### **Diagramas de Classes**
Os diagramas de classes são fundamentais na modelação de sistemas, sendo amplamente utilizados devido à sua capacidade de representar a estrutura e os elementos principais de um sistema de software. Estes diagramas são empregados em diversas etapas do processo de desenvolvimento de software, incluindo análise de requisitos, desenho, implementação e testes.

### Exemplo:
![exemplo](https://github.com/user-attachments/assets/26586e68-847a-44bb-a790-b90feeb4664a)



### **Composição dos Diagramas de Classes**
Os diagramas de classes são compostos pelos seguintes elementos:

#### **1. Classes**
As classes representam as "coisas" do problema modelado. São descritas por:
- **Identidade/Nome:** Identifica a classe.
- **Atributos:** Representam as property-string ou características da classe.
- **Operações:** Indicam os métodos ou ações que a classe pode realizar.

As classes podem ser identificadas pelos substantivos usados no discurso do problema, refletindo as entidades do mundo real, como *livros*, *leitores*, etc. 

![classes](https://github.com/user-attachments/assets/93862074-f8b6-4604-b4f0-ced17e2d3988)

#### **2. property-string**
São atributos ou associações de uma classe. Incluem visibility (pública, privada), nome, tipo, multiplicidade, valores padrão e outras property-string.

#### **3. Atributos**
property-string internas das classes, especificados na notação:
`visibility nome: tipo multiplicidade = valor_padrão {property-string}`.

Exemplo:
```plaintext
- nome: String [1] = "Título Padrão" {readOnly}
```
visibility define se é público (`+`), privado (`-`), protegido (`#`) ou específico de pacote (`~`).

![atributos](https://github.com/user-attachments/assets/2f1c2ab9-6212-4b68-9826-d4a117abb971)

![atributosRepre](https://github.com/user-attachments/assets/0b6331e4-86b7-4001-ad1e-a0a264e64256)

#### **4. Associações**
Representam relações entre classes, podendo ser unidirecionais ou bidirecionais. Exemplo: um *Leitor* pode reservar um *Livro*. Estas associações têm property-string, multiplicidade e podem ser usadas para modelar relações complexas.

![exemplo](https://github.com/user-attachments/assets/ee21d21e-5253-4b0e-807b-05eba806b89a)

![associacoes](https://github.com/user-attachments/assets/08f1b978-2622-4b20-a737-4c9befbb7f85)

![atributosvsassociacoes](https://github.com/user-attachments/assets/72e6f979-1239-48ed-97c6-b44d4b646d81)


#### **5. Multiplicidade**
Define quantos objetos podem participar de uma associação. Exemplos:
- `1`: Um objeto único.
- `0..1`: Opcional.
- `*`: Zero ou mais objetos.

### Outras formas:

![multiplicidade](https://github.com/user-attachments/assets/0279ff10-a735-42a1-93f2-a00044e294de)

![multiplicidade2](https://github.com/user-attachments/assets/87a4e71f-cf7b-423a-90d1-b62649aa275a)

![multiplicidade3](https://github.com/user-attachments/assets/d19c7696-9952-491b-9db2-9667c202f832)

## Ainda sobre Associações:

![bidirecionais](https://github.com/user-attachments/assets/9e9392fa-126e-480f-9c27-8e6f6a2f6a9a)

![bidirecionais](https://github.com/user-attachments/assets/904aad74-5f2f-448c-b01c-49e4074946a6)



#### **6. Operações**
Representam métodos executados pelas classes. A sintaxe segue:
`visibility nome (parameter-list): return type {property-string}`.

Exemplo:
```plaintext
+ verificarDisponibilidade(data: Date): Boolean
```
Incluem parâmetros de entrada/saída e podem ser classificados como *queries* (consultas), *modifiers* (modificadores), *getters* (leitura) ou *setters* (atribuição).

![operacoes](https://github.com/user-attachments/assets/27594c97-d049-4acb-aa96-c9269ee20f02)

![operacoes2](https://github.com/user-attachments/assets/30a48d59-b3fd-4ce4-a5f0-cbf6e93c2d19)

![operacoes3](https://github.com/user-attachments/assets/a03bf8df-706d-4c3a-8fcb-5e518b61da9b)




#### **7. Generalizações**
Permitem modelar heranças entre classes, com subclasses herdando property-string e operações das superclasses. Usada para agrupar entidades com características em comum.

![generalizacao](https://github.com/user-attachments/assets/1ae3b98b-ae47-4be3-8069-807c459d96c7)

![generalizacao2](https://github.com/user-attachments/assets/1a49d65a-eb6b-4bf5-a59e-2462649dc56a)

![generalizacao3](https://github.com/user-attachments/assets/94de0c85-fd69-409a-a1de-3265b64bae64)

![exemplo](https://github.com/user-attachments/assets/09843189-d851-431d-97d3-ecf33feb01a2)

![generalizacao4](https://github.com/user-attachments/assets/9fae1e2a-8b67-4981-b8af-08deda2b90fc)

![generalizacao5](https://github.com/user-attachments/assets/d753250a-c8c3-4710-83c8-4c7d19a759a6)

![generalizacao6](https://github.com/user-attachments/assets/7f5f61d4-77b9-40f0-b8f6-6631a45d131a)

![generalizacao7](https://github.com/user-attachments/assets/94aabc77-04d2-4205-b283-d7356200fddf)





#### **8. Notas e Comentários**
Adicionam explicações ou detalhes extras ao diagrama, podendo estar relacionadas a elementos específicos ou ao diagrama como um todo.

![notas](https://github.com/user-attachments/assets/673af6af-4ef6-40df-b5dc-9ba94c4da3dd)



#### **9. Dependências**
Representam relacionamentos onde alterações em um elemento afetam outro. Exemplo: se a classe *Empregado* for alterada, a interface *Janela de Benefícios* precisa ser ajustada.

![dependencia](https://github.com/user-attachments/assets/d60438f4-2265-4163-821a-e0e10f6cf431)

![exemplo](https://github.com/user-attachments/assets/47b8f043-38cf-4823-8b59-0e292e1bae9f)

![exemplo2](https://github.com/user-attachments/assets/2f244e4c-7c86-42b8-8b10-dc0c5db9bace)

![exemplo3](https://github.com/user-attachments/assets/1e6bcd16-1671-4cb9-9803-8c969dad7d47)

![dependencias](https://github.com/user-attachments/assets/37dc17cf-c621-4dcd-8c47-d66288857997)



#### **10. Restrições**
Expressam regras ou condições específicas para o sistema, podendo ser especificadas em linguagem natural, programação ou UML Object Constraint Language (OCL).

![restricoes](https://github.com/user-attachments/assets/d4ae2a08-ce28-430c-9009-db0f905b2022)



### **Elementos Avançados**
- **Agregações e Composições:** Relações do tipo "parte de". A composição implica uma dependência mais forte: a parte não pode existir sem o todo.

![agregacaoComposicao](https://github.com/user-attachments/assets/e5071adf-7f98-48e8-a393-f60f37ae055b)



- **Classes Associativas:** Adicionam atributos ou operações às associações.

![associativas](https://github.com/user-attachments/assets/64f2a3ae-0a3a-4a60-95ca-1442c6526b79)

![associativas2](https://github.com/user-attachments/assets/a5aa0bda-a8fc-4c61-8519-d08dbe51b247)

- **Enumerações:** Conjuntos de valores simbólicos possíveis para um atributo.

![enum](https://github.com/user-attachments/assets/e6c931b4-21dc-4983-93ca-24cacd051bb6)



- **Classes Abstratas e Interfaces:** Representam conceitos genéricos ou contratos que outras classes implementam. Classes abstratas não podem ser instanciadas diretamente, e interfaces definem operações sem implementação.

![abstratas](https://github.com/user-attachments/assets/50e01ff2-2d45-4afd-8bb1-725cba4593d5)

![abstratas2](https://github.com/user-attachments/assets/e3d0f3d0-f204-4810-a3bd-e40c3343bc52)

![abstratas3](https://github.com/user-attachments/assets/981e9741-472e-48cd-96ce-596c9818e388)

- **Mensagens:**

![mensagens](https://github.com/user-attachments/assets/da4403d9-70e0-4615-99c2-317d63b14a8f)
![exemplo](https://github.com/user-attachments/assets/a2d26cdb-45de-4a79-ac89-a61b1a0ed3a1)


---









# 7. UML - Diagramas de Interação

### **Introdução aos Diagramas de Interação**
Os diagramas de interação em UML tratam dos aspetos dinâmicos do sistema, descrevendo colaborações entre objetos durante comportamentos específicos. Estes diagramas podem capturar o comportamento em cenários de utilização únicos, destacando as mensagens trocadas entre os objetos. Existem dois tipos principais:

1. **Diagramas de sequência**: enfatizam a ordenação temporal das mensagens.
2. **Diagramas de comunicação** (ou colaboração na UML 1.x): focam-se na organização e nos dados.


### **Diagramas de Sequência**
#### **Características**
- **Foco**: na interação temporal entre participantes (objetos ou instâncias).
- **Notação**: cada participante é representado por uma linha de vida (lifeline) vertical.
- **Mensagens**: são trocadas entre linhas de vida, ordenadas de cima para baixo.

#### **Cenários de Exemplo**
- Cálculo do preço de uma encomenda:
  1. Analisar os itens de todas as linhas.
  2. Determinar preços com base nas regras dos produtos.
  3. Calcular descontos relacionados ao cliente.

![exemplo](https://github.com/user-attachments/assets/ee53db54-52d3-4ba5-9eaf-7e3f3aaeaebb)

![exemplo2](https://github.com/user-attachments/assets/b86fbd13-dfa0-445a-be83-5538d9b7d38b)

![sequencia](https://github.com/user-attachments/assets/6f19e053-697d-4c48-b202-0fa37eb9ca8a)

![sequencia2](https://github.com/user-attachments/assets/1a093fcb-6d9c-46a1-b9ab-a3a3c2420c77)

![sequencia3](https://github.com/user-attachments/assets/1d174610-3a69-44d2-adf4-a4ea2667ba1c)

![sequenciaImagem](https://github.com/user-attachments/assets/2a409452-71a8-430e-a6a0-70b43c9a5008)

![sequencia4](https://github.com/user-attachments/assets/2abfcd19-4e94-418a-bc7e-61006db93496)


#### **Estilos de Interação**
- **Controlo centralizado**: Todo o processamento é feito no mesmo local, mais simples.
- **Controlo distribuído**: o processamento é dividido entre os objetos participantes, permitindo maior modularidade e polimorfismo.

![sequencia5](https://github.com/user-attachments/assets/5133ffaf-5fa3-4e71-aa95-6c5f9c32887b)

![imagem](https://github.com/user-attachments/assets/c3373cf3-9f3a-4550-afeb-c1a8f0a2ad52)

#### **Mensagens e Notações**
- **Mensagens síncronas**: o remetente espera pela conclusão da operação (seta fechada).
- **Mensagens assíncronas**: o remetente prossegue imediatamente após enviar a mensagem (seta aberta).




- **Ciclos e condições**:
  - Operadores como `loop` (ciclo) e `alt` (alternativas) indicam iteração e decisões condicionais.
  - Frames de interação (introduzidos no UML 2.x) delimitam fragmentos do diagrama com guarda e operador.
    

![operadores](https://github.com/user-attachments/assets/f9762e9c-af6d-4371-afe9-d6a06be9885a)

![operadores2](https://github.com/user-attachments/assets/b99d3cd5-9388-4b7e-b7fa-2b3be65ba987)




#### **Participantes**
- Representam objetos de classe. Podem ser identificados com ou sem referência ao tipo/classe (ex.: `joao : Customer`).

#### **Criação e Eliminação de Participantes**
- Participantes podem ser criados (usando mensagens como `new`) ou eliminados (marcados com um "X grande").


### **Diagramas de Comunicação**
#### **Características**
- **Foco**: nos links de dados entre participantes e nas mensagens trocadas.
- **Participantes**: posicionados livremente, ligados por associações ou links transientes (anotados com «local»).
- **Mensagens**: numeradas para indicar a ordem, com notação sequencial (1, 2, 3...) ou nested decimal (1.1, 1.2...).

![exemplo](https://github.com/user-attachments/assets/b7c93af7-d916-4981-b01f-457e434e79b1)

![exemplo2](https://github.com/user-attachments/assets/309fca79-a761-4a2b-a5e7-f7c75ae1971e)



#### **Comparação com Diagramas de Sequência**
- **Sequência**: ideal para analisar a ordem das chamadas.
- **Comunicação**: útil para explorar alternativas e ligações entre participantes. É mais flexível para alterações.

---












# 8. Gestão de configurações



### **Introdução à Gestão de Configurações**
- **Mudanças constantes**: O software é alterado frequentemente, originando várias versões que precisam ser geridas.
- **Gestão de configurações**: Envolve políticas, ferramentas e processos para controlar mudanças, garantindo rastreabilidade e organização.



### **Atividades Principais**
1. **Gestão de alterações**:
   - Rastrear pedidos de mudanças, custos e impactos.
   - Decidir quais alterações implementar.

2. **Gestão de versões**:
   - Manter rastreabilidade de componentes e evitar interferências entre desenvolvedores.

3. **Criação do sistema**:
   - Compilar e ligar componentes para criar uma versão executável.

4. **Gestão de releases**:
   - Preparar software para entrega e manter histórico de versões disponibilizadas.

![atividades](https://github.com/user-attachments/assets/8c1bf685-3a36-4a94-9b2b-fcde55c0fdc6)




### **Processos Ágeis e Gestão de Configurações**
- Essencial em **metodologias ágeis**, devido a múltiplas alterações diárias.
- Fluxo típico:
  - Código é copiado do repositório para edição.
  - Após alterações e testes locais, é reenviado para o repositório partilhado.

![etapas](https://github.com/user-attachments/assets/64e1d85a-0428-4e47-8282-a15b79892dad)


### **Gestão em Sistemas Multi-Versão**
- Sistemas complexos possuem múltiplas versões simultaneamente.
- Equipas diferentes podem trabalhar em versões distintas, exigindo processos claros de integração.

![imagem](https://github.com/user-attachments/assets/886fe595-dbb6-4fb9-abe1-2181e5477055)




### **Terminologia Chave**
- **Baseline**: Conjunto fixo de versões de componentes, garantindo reprodução.
- **Branching**: Criação de novas codelines (ramificações) a partir de versões existentes.
- **Codeline**: Sequência de versões de um componente ou item de configuração.
- **Merging**: Combinação de codelines distintas para criar novas versões.
- **Repository**: Base de dados partilhada para versões de software e alterações.
- **Configuration (version) control**:  
  - Processo de assegurar que versões de sistemas e componentes sejam registadas e mantidas.
  - Permite gerir mudanças e identificar todas as versões de componentes durante o ciclo de vida do sistema.

- **Configuration item ou software configuration item (SCI)**:  
  - Qualquer elemento associado a um projeto de software (design, código, dados de teste, documentação, etc.).
  - Possui versões controladas e um nome único para identificação.

- **Mainline**:  
  - Sequência de baselines que representam diferentes versões de um sistema.
  - Serve como a principal linha de desenvolvimento de onde versões derivam.

- **Release**:  
  - Versão de um sistema entregue a clientes ou utilizadores para uso.
  - Pode ser interno (para teste) ou externo (para produção).

- **System building**:  
  - Criação de uma versão executável do sistema através da compilação e ligação dos componentes, bibliotecas e ficheiros de configuração apropriados.

- **Version**:  
  - Instância de um item de configuração que difere de outras instâncias em algum aspeto.
  - Identificada de forma única para rastreabilidade.

- **Workspace**:  
  - Área de trabalho privada onde desenvolvedores podem modificar software sem impactar o trabalho de outros.
  - Permite desenvolvimento individual e testes locais antes do commit.


### **Gestão de Versões**
A gestão de versões é o processo de manter o rastreamento das diferentes versões dos componentes de software e dos itens de configuração de um sistema. Este processo garante que alterações feitas por diferentes programadores não interfiram umas com as outras. Pode ser descrito em dois elementos principais:

1. **Codelines**:
   - Representam uma sequência de versões de código derivadas de versões anteriores.
   - Geralmente associadas aos componentes do sistema, permitindo a evolução independente de partes do software.
   - Permitem criar diferentes versões de um componente, dependendo das necessidades do projeto.

2. **Baselines**:
   - Definem uma configuração específica de um sistema, especificando:
     - As versões exatas dos componentes incluídos.
     - Bibliotecas externas usadas.
     - Ficheiros de configuração associados.
   - São cruciais para garantir a reprodutibilidade de versões específicas do sistema.

![imagem2](https://github.com/user-attachments/assets/8a96fb13-af73-4ebb-8afa-906bcaf8d5b5)



#### **Sistemas de Gestão de Versões (VCS)**
Os sistemas de gestão de versões são essenciais para gerir e manter o histórico de alterações em projetos de software. Eles permitem identificar, armazenar e controlar diferentes versões do sistema e dos seus componentes.

1. **Tipos de VCS**:
   - **Centralizados**:
     - Utilizam um único repositório central para gerir todas as versões.
     - Exemplos: **Subversion (SVN)**.
   - **Distribuídos**:
     - Cada desenvolvedor mantém uma cópia local do repositório central.
     - Exemplos: **Git**.

2. **Características essenciais**:
   - Identificação única de versões e releases.
   - Registo detalhado de todas as alterações realizadas.
   - Suporte ao desenvolvimento individual e simultâneo de múltiplos projetos.
   - Armazenamento eficiente, evitando duplicação de dados.


#### **Repositórios Públicos e Privados**
Os repositórios desempenham um papel central na gestão de configurações, podendo ser públicos ou privados:

1. **Repositório do Projeto**:
   - Versão "master" dos componentes.
   - Usado para criar as **baselines** durante o processo de **system building**.

2. **Repositório Privado**:
   - Desenvolvedores copiam componentes para um repositório local (check-out).
   - Após finalizar alterações, fazem check-in no repositório do projeto.


#### **Controle de Versões Centralizado**
Em sistemas de versionamento centralizados:
- Os programadores copiam (check-out) componentes ou pastas do repositório central para suas áreas de trabalho.
- Após alterações, realizam check-in no repositório central.
- Se vários programadores trabalham no mesmo componente, o VCS alerta sobre potenciais conflitos (caso o componente já tenha sido modificado).

![imagem3](https://github.com/user-attachments/assets/c0ea3d5b-9d35-4912-b39c-31d661bf3181)




#### **Controle de Versões Distribuído**
No modelo distribuído, como em sistemas Git:
- Um **repositório master** é mantido num servidor central.
- Programadores criam clones do repositório completo, armazenando-o localmente.
- Alterações são feitas no clone local, e após testes e commits locais, as mudanças são enviadas para o repositório master através de **push**.

**Vantagens do modelo distribuído**:
1. **Backup automático**:
   - Em caso de corrupção do repositório master, o trabalho pode ser recuperado pelas cópias locais.
2. **Modo offline**:
   - Alterações podem ser realizadas e testadas sem conexão com o repositório central.
3. **Autonomia**:
   - Programadores conseguem compilar e testar todo o sistema localmente.

![imagem4](https://github.com/user-attachments/assets/5a30bceb-9eb8-43b9-871a-09a60e0cf461)


#### **Desenvolvimento Open Source**
A gestão de versões distribuída é crucial para o desenvolvimento open source, permitindo:
- Trabalhar simultaneamente em componentes, sem necessidade de coordenação central.
- Programadores gerem repositórios públicos, enviando novas versões através de **push**.
- Um gestor decide quando incorporar as alterações no repositório master.



![imagem5](https://github.com/user-attachments/assets/fd07cbc9-cced-4fd1-870b-6d1566fd4479)




### **Branching e Merging**
- **Branching**: Permite trabalho independente em ramificações.
- **Merging**: Integra alterações de várias ramificações, sendo automático se alterações forem independentes.

![imagem6](https://github.com/user-attachments/assets/7adc9290-6b40-427e-b3b1-89993b7858c7)

### Gestão de armazenamento

![armazenamento](https://github.com/user-attachments/assets/76b8702a-348e-4d63-ab1b-c3c25bb6f6fe)

![imagem7](https://github.com/user-attachments/assets/c1327677-ce0e-47b2-b97f-f444d1411cc0)

![armazenamentoGit](https://github.com/user-attachments/assets/aa1e40df-9031-4939-89b0-1e9f6331270c)



### **Construção do Sistema (System Building)**
- Processo de compilar e linkar componentes para criar uma versão executável.
- **Plataformas de construção**:
  - **Plataforma de desenvolvimento**: Área privada de trabalho.
  - **Build server**: Criação de versões finais do sistema.
  - **Ambiente de produção**: Onde o sistema é executado.

![imagem8](https://github.com/user-attachments/assets/5c4e455a-8d57-40b6-b2b7-a66b6c54c09d)

### Build System
![BuildSystem](https://github.com/user-attachments/assets/575a617e-5ad0-4216-9dae-b975b083a2e0)

![BuildSystem2](https://github.com/user-attachments/assets/5ddc2645-1c4d-42e9-8c58-5ce8868f1375)

![imagem9](https://github.com/user-attachments/assets/827cf855-4b60-4533-9383-43679fe8ca7d)


### **Métodos Ágeis e Integração Contínua**
- **Etapas principais**:
  1. Check-out do código para desenvolvimento.
  2. Testes automáticos locais.
  3. Check-in no VCS e construção no build server.
  4. Commit final, após testes no servidor.

![integracaoContinua](https://github.com/user-attachments/assets/fc017671-5d2d-48b7-b1ef-a357a705a7ca)


- **Vantagens**:
  - Rápida identificação e correção de erros.
  - Atualizações constantes na versão principal.
  
- **Desvantagens**:
  - Tempo elevado de construção em sistemas grandes.
  - Dificuldade de teste em plataformas diferentes.



### **Gestão de Armazenamento**
- Sistemas antigos utilizavam **deltas** para minimizar espaço.
- No Git, utiliza-se compressão e packfiles para gestão eficiente.




















