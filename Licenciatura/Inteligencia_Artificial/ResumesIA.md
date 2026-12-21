# Chapter 1 - Artificial Intelligence

#### **2. Definição de Inteligência Artificial**
Existem diferentes formas de definir IA, agrupadas em quatro categorias principais:

1. **Sistemas que pensam como humanos** – Envolve processos cognitivos e a simulação da mente humana.
2. **Sistemas que pensam racionalmente** – Baseia-se na lógica e nas leis do pensamento.
3. **Sistemas que agem como humanos** – Tentam replicar o comportamento humano.
4. **Sistemas que agem racionalmente** – São projetados para tomar decisões ótimas com base nas informações disponíveis.


#### **3. Agir como um Humano: O Teste de Turing**
Alan Turing, em 1950, propôs o **Teste de Turing** como um critério para avaliar a inteligência de uma máquina. A ideia central é que, se uma máquina puder enganar um humano por um tempo suficiente em uma conversa, então pode ser considerada inteligente.

Principais pontos sobre o Teste de Turing:
- Previsto que até o ano 2000, um computador poderia enganar 30% das pessoas por pelo menos 5 minutos.
- Identificou os principais desafios da IA, como conhecimento, raciocínio, compreensão da linguagem e aprendizagem.
- Possui limitações, pois não é um teste matemático ou reprodutível.



#### **4. Pensar como um Humano: Ciência Cognitiva**
Com a **revolução cognitiva** nos anos 1960, passou-se a estudar a mente como um sistema de processamento de informações.

- Existem duas abordagens principais:
  1. **Top-down** – Modela-se o comportamento humano e testa-se sua precisão.
  2. **Bottom-up** – Usa-se dados neurológicos para compreender o funcionamento da mente.

No entanto, tanto a ciência cognitiva quanto a IA ainda não conseguiram explicar a inteligência geral humana.


#### **5. Pensar Racionalmente: Leis do Pensamento**
Desde Aristóteles, busca-se entender as regras lógicas que governam o pensamento humano. Isso levou ao desenvolvimento da lógica formal e da matemática aplicada à IA.

Problemas dessa abordagem:
- Nem todo comportamento inteligente segue regras lógicas estritas.
- A lógica não indica quais pensamentos são mais relevantes ou úteis em um determinado momento.



#### **6. Agir Racionalmente: O Conceito de Agente Racional**
A abordagem mais aceita hoje em IA é a dos **agentes racionais**:
- Um **agente** é uma entidade que percebe o ambiente e age para alcançar os seus objetivos.
- Um agente racional **toma decisões ótimas** com base nas informações disponíveis.
- Como a racionalidade perfeita é impossível devido a limitações computacionais, busca-se um desempenho ótimo dentro dos recursos disponíveis.



#### **7. História da Inteligência Artificial**
A IA tem raízes em várias disciplinas, como filosofia, matemática, psicologia, economia, linguística e neurociência. Alguns marcos históricos incluem:

- **1943** – McCulloch & Pitts modelam o cérebro como circuitos booleanos.
- **1950** – Turing publica *Computing Machinery and Intelligence*.
- **1956** – Conferência de Dartmouth cunha o termo "Inteligência Artificial".
- **1965-74** – Desenvolvimento de algoritmos lógicos e descoberta da complexidade computacional.
- **1980-88** – Explosão dos sistemas especialistas.
- **1988-93** – "Inverno da IA", declínio dos sistemas especialistas.
- **1995 em diante** – Retorno das redes neurais, avanço da aprendizagem de máquina e foco em agentes inteligentes.
































---

# Chapter 2 - Agentes Inteligentes

#### **2. Agentes e Ambiente**
Um **agente** é qualquer entidade que percebe o seu ambiente e age sobre ele. Exemplos incluem humanos, robôs, software (*softbots*) e até termóstatos.

- Um **agente** recebe **perceções** do ambiente através de sensores.
- Com base nessas perceções, o agente executa **ações** através de atuadores.
- A função do agente é expressa matematicamente como:
  \[
  f : P^* → A
  \]
  onde \( P^* \) representa a sequência de perceções e \( A \) representa o conjunto de ações possíveis.

![AgentesAmbiente](https://github.com/user-attachments/assets/25390ffb-8118-47a4-a780-84f3d3914e36)



Exemplo: O **mundo do aspirador de pó**  
- O agente (aspirador) pode perceber a sua posição e se há sujidade.  
- Pode tomar ações como "Esquerda", "Direita", "Aspirar" ou "Nada".

![aspirador](https://github.com/user-attachments/assets/01443092-229f-465a-9b46-fa54b24a88e5)

![aspirador2](https://github.com/user-attachments/assets/8910e0fc-5d62-4769-8a5e-e54d1c47875d)




#### **3. Racionalidade e Medida de Desempenho**
Um **agente racional** escolhe a ação que maximiza a sua medida de desempenho esperada, com base nas perceções recebidas.

- **Importante:** Ser racional **não significa** ser omnisciente ou prever todos os resultados possíveis. A racionalidade depende da informação disponível e da capacidade de tomar decisões com base nela.

Exemplo: O aspirador pode ter diferentes critérios de desempenho:
1. Contar o número de quadrados limpos num determinado tempo.
2. Maximizar a eficiência, penalizando movimentos desnecessários.
3. Evitar um número excessivo de áreas sujas.



#### **4. PEAS – Componentes de um Agente Inteligente**
Para projetar um agente inteligente, é necessário definir quatro componentes fundamentais:

1. **Medida de desempenho** – Como avaliar se o agente está a agir corretamente?
2. **Ambiente** – Onde o agente opera?
3. **Atuadores** – Como o agente interage com o ambiente?
4. **Sensores** – Como o agente recolhe informações?

Exemplo: **Táxi autónomo**
- **Medida de desempenho**: Segurança, eficiência, conforto, tempo de chegada.
- **Ambiente**: Estradas, tráfego, peões, condições meteorológicas.
- **Atuadores**: Acelerador, travões, volante.
- **Sensores**: Câmeras, radares, GPS.

Exemplo: **Agente de compras online**
- **Medida de desempenho**: Preço, qualidade, rapidez da compra.
- **Ambiente**: Websites de compras.
- **Atuadores**: Navegação na web, preenchimento de formulários.
- **Sensores**: Leitura de páginas HTML.



#### **5. Tipos de Ambientes**
Os ambientes onde os agentes operam podem ser classificados segundo várias dimensões:

| Tipo de Ambiente          | Solitário  | Backgammon | Compras Online | Táxi Autónomo |
|--------------------------|------------|------------|----------------|---------------|
| **Observável?**          | Sim        | Sim        | Não            | Não           |
| **Determinístico?**      | Sim        | Não        | Parcialmente   | Não           |
| **Episódico?**          | Não        | Não        | Não            | Não           |
| **Estático?**           | Sim        | Semi       | Semi           | Não           |
| **Discreto?**            | Sim        | Sim        | Sim            | Não           |
| **Agente único?**        | Sim        | Não        | Sim            | Não           |

- **Ambientes determinísticos**: As ações do agente levam sempre ao mesmo resultado.
- **Ambientes parcialmente observáveis**: O agente não tem acesso a todas as informações do ambiente.
- **Ambientes dinâmicos**: O ambiente muda ao longo do tempo, independentemente das ações do agente.
- O **mundo real** é **parcialmente observável, estocástico, sequencial, dinâmico, contínuo e multiagente**.


#### **6. Tipos de Agentes**
Existem quatro tipos principais de agentes:

1. **Agentes de Reflexos Simples** – Baseiam-se em regras do tipo "se-então".
   - Exemplo: O aspirador de pó que age apenas com base na perceção atual (se o chão está sujo, aspira).

![AGS](https://github.com/user-attachments/assets/b5a3b93a-4ed9-4020-8069-5b010cecb73f)

  
2. **Agentes de Reflexos com Estado** – Guardam um histórico das perceções para tomar decisões melhores.
   - Exemplo: Um termóstato que lembra a temperatura passada para evitar ajustes desnecessários.

![ARE](https://github.com/user-attachments/assets/87086079-7b27-49c4-ac2a-7884df25b477)


3. **Agentes Baseados em Objetivos** – Escolhem ações para alcançar um objetivo específico.
   - Exemplo: Um GPS que planeia uma rota para chegar ao destino.

![AGO](https://github.com/user-attachments/assets/80ca4cf0-09be-4070-97e2-c8f5532fef38)


4. **Agentes Baseados em Utilidade** – Além de objetivos, maximizam uma função de utilidade para encontrar a melhor solução possível.
   - Exemplo: Um carro autónomo que não apenas chega ao destino, mas prioriza conforto e economia de combustível.

![ABU](https://github.com/user-attachments/assets/25c96043-7336-4370-a173-68063b87e70e)


**Agentes podem aprender**  
Os agentes podem melhorar o seu desempenho com o tempo através de **aprendizagem**, ajustando suas ações com base no feedback recebido.


![AA](https://github.com/user-attachments/assets/edb78b05-67a9-449e-993f-abba99c2802a)




#### **7. Resumo**
- **Agentes** são sistemas que percebem o ambiente e tomam ações através de sensores e atuadores.
- **Medida de desempenho** avalia a eficácia do agente.
- **PEAS** define os elementos essenciais para projetar um agente.
- **Ambientes** podem ser observáveis, dinâmicos, determinísticos, etc.
- **Tipos de agentes** variam de simples reativos até baseados em objetivos e utilidade.


































