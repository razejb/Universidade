# 1ª freq 👇

# 1. Introdução - Características de um Sistema Distribuído

1. **Introdução a Sistemas Distribuídos e Paralelismo**:
   - **Sistemas de Multiprocessadores**: Utilizam memória partilhada com uma interconexão de alta velocidade, como em SMPs (Multiprocessadores Simétricos).
   - **Sistemas de Multicomputadores**: Contêm memória não partilhada e normalmente são homogéneos em hardware e software. Incluem clusters de PCs ou estações de trabalho, permitindo paralelismo massivo e conexão via redes de alta velocidade.
   - **Computação e Programação Paralela**: A computação paralela usa múltiplos recursos simultaneamente, enquanto a programação paralela envolve o design específico para suportar essa computação.

2. **Definição e Características dos Sistemas Distribuídos**:
   - Um SD é composto por elementos computacionais autónomos interconectados que aparentam ser um único sistema para o utilizador. A comunicação ocorre por troca de mensagens, e a distribuição dos componentes pode ser geográfica, permitindo concorrência e potencial para falhas isoladas.
   - **Motivações**: Construir SD permite a partilha eficiente de recursos (hardware, periféricos, software), essenciais em ambientes onde a centralização é inviável ou indesejável.

![caracteristicas](https://github.com/user-attachments/assets/e04b9e8e-e68c-43aa-983a-340b18165a6d)


3. **Desafios e Falhas em SD**:
   - **Falhas e Recuperação**: Os SD enfrentam falhas parciais (ex. falhas de disco) e exigem mecanismos de detecção e recuperação, como replicação para tolerância a falhas e rollback.
   - **Tendências e Aplicações**: SD são fundamentais em várias áreas, como comércio eletrónico (ex. Amazon, PayPal), redes sociais, entretenimento (ex. YouTube), e setores como saúde, educação, transportes e ciência.

4. **Exemplos de SD**:
   - **Internet**: Um exemplo clássico de SD, interligando milhões de dispositivos (PCs, servidores, smartphones) através de redes de comunicação e normas, como o TCP/IP.

![Internet](https://github.com/user-attachments/assets/1cb079fa-00f2-48ab-b688-0b970a2c0142)



   - **Intranet e Web**: A intranet é uma rede privada dentro da internet com políticas de segurança específicas, enquanto a Web (WWW) oferece acesso a recursos interligados e multimédia, criada por Tim Berners-Lee no CERN.


![Intranet](https://github.com/user-attachments/assets/8902ee04-e69d-4859-85ce-d695be1663cd)


5. **Arquitetura Cliente-Servidor**:
   - Em SD, o modelo cliente-servidor é comum, onde o cliente solicita serviços ao servidor, o qual processa os pedidos. Conceitos como “processo” e “thread” são fundamentais para entender esta dinâmica.

6. **Características de Abertura e Escalabilidade**:
   - **Sistema Aberto**: Um SD é “aberto” se pode ser expandido sem comprometer serviços existentes, como a Web, onde novos documentos podem ser publicados facilmente.
   - **Escalabilidade**: SD escaláveis continuam funcionais com o aumento de recursos ou utilizadores, minimizando perda de performance e prevenindo gargalos, como o esgotamento de endereços IPv4.

7. **Preocupações em SD**:
   - **Heterogeneidade**: SD contêm elementos variados (diferentes sistemas operativos, redes, hardware), o que é resolvido com **middleware**, uma camada que esconde essas diferenças.

![middleware](https://github.com/user-attachments/assets/3cb24185-85ab-4dc6-8c2c-7f74b3ae00cb)

   - **Segurança**: Inclui garantir a confidencialidade, integridade, autenticação e não-repúdio dos dados e operações.
   - **Concorrência e Transparência**: SD permitem a execução simultânea de várias tarefas e procuram tornar invisíveis os detalhes da distribuição para o utilizador.

8. **Tipos de Transparência em SD**:
   - Transparência de acesso, localização, concorrência, replicação, falhas, mobilidade, performance e escala são essenciais para uma experiência de uso integrada, onde a distribuição dos recursos não interfere na usabilidade e eficiência.

---

















# 2. Modelos: Físico, de Arquitetura e de Análise Fundamental


1. **Abstrações e Modelos**:
   - Abstrações são fundamentais em SD, simplificando problemas complexos e estruturando-os em níveis. A falta de memória partilhada e de um relógio global em SD introduz desafios como concorrência e falhas.
   - Existem três modelos principais: 
     - **Físico**: foca-se nos componentes de hardware e nas suas interligações.
     - **Arquitetura**: define as relações entre clientes e servidores.
     - **Análise Fundamental**: aborda interações, falhas e segurança.

2. **Modelo Físico**:
   - Representa a estrutura de hardware, identificando dispositivos e interligações sem detalhar tecnologias específicas.
   - Os SD evoluíram desde redes locais e PCs na década de 1990 para sistemas com dispositivos móveis e redes globais.

3. **Dificuldades e Ameaças**:
   - SD apresentam desafios devido à heterogeneidade (hardware, redes, protocolos) e problemas como sincronização e ataques externos (ex. DoS).
   - Falhas internas (como falhas de sincronização) e externas (como ataques) impactam a integridade e a disponibilidade dos serviços.

4. **Modelos de Arquitetura**:
   - **Client-Server**: organização clássica onde clientes fazem pedidos e servidores respondem.

![Client-Server](https://github.com/user-attachments/assets/cb7144c1-095e-4afb-be64-4962747a69ac)


   - **Peer-to-Peer**: sem distinção clara entre clientes e servidores; cada nó pode atuar como ambos.

![Peer-to-Peer](https://github.com/user-attachments/assets/beecea4f-74ca-4a12-8082-3902bd5587a1)

   - **Modelos Multicamada**: como two-tier e three-tier, segmentam as funcionalidades para facilitar escalabilidade e manutenção.

![multicamada](https://github.com/user-attachments/assets/a60bedb2-897d-45ff-9b2f-ced92b4f575c)


5. **Middleware**:
   - Atua como uma camada que oferece abstração e oculta a complexidade dos SD, permitindo que diferentes sistemas operem em conjunto.

6. **Paradigmas de Comunicação**:
   - **IPC (Inter-Process Communication)** e **Invocação Remota** (RPC, RMI) facilitam a troca de informações entre processos.
   - **Comunicação Indireta**: utiliza publish-subscribe, message queues e memória partilhada distribuída, adequados para ambientes com alta concorrência.

7. **Preocupações Arquiteturais**:
   - A arquitetura de um SD precisa de suportar escalabilidade, fiabilidade e facilidade de manutenção, atendendo a desafios como balanceamento de carga, cache e replicação.

8. **Variantes do Modelo Cliente-Servidor**:
   - **Múltiplos Servidores**: um serviço pode ser distribuído por múltiplos servidores, com dados particionados ou replicados para maior disponibilidade e desempenho.


![multiplosServidores](https://github.com/user-attachments/assets/4094fbe3-4951-4b51-b2fb-752d8243bd04)

   - **Cache e Proxy**: aumentam a eficiência ao manter cópias locais dos dados, reduzindo a carga de rede.

![proxyCache](https://github.com/user-attachments/assets/299e18a8-1f4b-451d-ad7a-77bd071d54ae)


   - **Código Móvel**: permite que aplicações (ex. applets) executem processos em locais remotos, adaptando-se à necessidade de recursos localizados.

![codigoMovel](https://github.com/user-attachments/assets/65e502cc-d188-4a1c-8578-86a6345eee93)
![codigoMovel2](https://github.com/user-attachments/assets/4777f539-c596-4d75-9c82-65779c30299d)


9. **Spontaneous Networking**:
   - Redes espontâneas permitem a conexão dinâmica de dispositivos móveis com redes locais, um conceito crucial para ambientes de mobilidade e colaboração ad hoc (para determinado fim).

![spontaneousNetworking](https://github.com/user-attachments/assets/e6d40e9c-268f-4d3c-a872-e2d0fca9af48)


10. **Modelos de Análise Fundamental**:
    - **Interação**: examina o desempenho e a comunicação entre processos, considerando a latência e o jitter.
    - **Falhas**: classifica falhas em omissão, arbitrárias (bizantinas) e temporais, cada uma com impactos específicos no funcionamento do SD.
    - **Segurança**: protege objetos e canais contra ameaças, assegurando autenticação e confidencialidade.

11. **Modelos de Consistência e Ordenação**:
    - **Ordenação Linearizável**: estabelece uma sequência cronológica global de operações, útil em ambientes onde a ordem de eventos é crítica.
    - **Ordenação Causal**: permite apenas a ordenação parcial de eventos que estão causalmente relacionados, aplicável em ambientes com alto nível de concorrência.

12. **Modelos de Segurança e Ameaças**:
    - SD estão expostos a ameaças tanto nos processos (clientes e servidores) quanto nos canais de comunicação. Medidas de segurança incluem criptografia, autenticação e uso de canais seguros para mitigar riscos.

![seguranca](https://github.com/user-attachments/assets/1c839d14-7791-496f-bb89-d685fa5b6393)

![seguranca2](https://github.com/user-attachments/assets/31165a88-29dd-4fed-bf89-1d4dd899fe85)

![seguranca3](https://github.com/user-attachments/assets/49d0a12c-555b-4ced-9d4d-f66569ec1fa1)


---

















# 3. Comunicação em Sistemas Distribuídos - camada inferior de middleware

1. **Introdução à Comunicação em SD**:
   - A camada inferior de middleware trata da comunicação entre processos, incluindo representação externa de dados e "marshalling" (processo de converter estruturas de dados para transmissão e recepção entre sistemas).

2. **Protocolos de Internet (UDP e TCP)**:
   - **UDP (User Datagram Protocol)**: Protocolo não confiável para envio de pacotes independentes, ideal para aplicações que toleram perdas, como DNS. Não garante confirmação ou ordem de entrega, cabendo à aplicação lidar com falhas de omissão.
   - **TCP (Transmission Control Protocol)**: Protocolo confiável que assegura entrega ordenada e sem duplicação, usando confirmações e controlos de fluxo. É mais adequado para aplicações como HTTP e FTP que necessitam de uma comunicação confiável.

3. **Modelos de Comunicação (Síncrona vs. Assíncrona)**:
   - **Comunicação Síncrona**: O envio e a recepção das mensagens são bloqueantes; ambos os processos esperam até a troca ser concluída.
   - **Comunicação Assíncrona**: Envio é imediato, não bloqueante, permitindo ao emissor continuar sem esperar pela confirmação de recepção.

4. **Conceitos de Sockets e Portos**:
   - **Socket**: Abstração que permite a comunicação entre processos através da rede, associando o processo a um endereço e porto específico.
   - **Porto**: Identificador que define a aplicação destino na máquina, essencial para estabelecer comunicação com múltiplos processos.

![SocketPorto](https://github.com/user-attachments/assets/c9bb37ee-8532-4c51-9fac-af876953ac9e)


5. **Representação Externa de Dados (RED) e Marshalling**:
   - A RED é necessária para transformar dados em sequências de bytes para transmissão. Ferramentas comuns incluem CORBA CDR(Common Data Representation), Serialização Java, JSON e Protocol Buffers.
   - **Marshalling**: Processo de converter estruturas de dados para um formato padrão antes da transmissão, com "unmarshalling" revertendo para o formato original.

![CORBA-CDR](https://github.com/user-attachments/assets/569536b5-3d14-4e74-b7e5-18ecfd3fd8bc)

![MensagemCORBA-CDR](https://github.com/user-attachments/assets/7a1236d3-03c9-43fc-b86f-58e93fdc455d)

![MarshallingCORBA](https://github.com/user-attachments/assets/43ff89ce-4fa5-43a9-9d7a-0298d9ff13bb)


6. **Protocolos Request-Reply e RPC (Remote Procedure Call)**:
   - **Request-Reply**: Usa primitivas "doOperation", "getRequest" e "sendReply" para troca de mensagens síncronas. Confiável quando usado com TCP; caso use UDP, requer mecanismos adicionais para lidar com falhas.
   - **RPC**: Expande o modelo Request-Reply, permitindo a invocação remota de métodos como se fossem locais, útil para integração de funções em sistemas distribuídos.

![RR](https://github.com/user-attachments/assets/ea420f5d-7645-4b12-a0da-6f8764190814)

![RPC](https://github.com/user-attachments/assets/e67a39d8-1ded-4736-9c8a-d8c0bd491910)


7. **Comunicação em Grupo e Multicast IP**:
   - **Multicast**: Permite que uma mensagem seja enviada a vários processos (membros de um grupo), sem garantias de entrega ordenada, essencial para notificações e replicação de dados.


   - **Multicast IP**: Usa endereços de classe D para direcionar pacotes a múltiplos receptores sem necessidade de pertencer ao grupo.


```Java
   import java.net.*;
   import java.io.*;
   public class MulticastPeer{
      public static void main(String args[]){
      // args give message contents & destination multicast group (e.g. "228.5.6.7")
      MulticastSocket s =null;
      try {
            InetAddress group = InetAddress.getByName(args[1]);
            s = new MulticastSocket(6789);
            s.joinGroup(group);
            byte [] m = args[0].getBytes();
            DatagramPacket messageOut =
               new DatagramPacket(m, m.length, group, 6789);
            s.send(messageOut);

            // get messages from others in group
               byte[] buffer = new byte[1000];
               for(int i=0; i< 3; i++) {
                  DatagramPacket messageIn =
                     new DatagramPacket(buffer, buffer.length);
                  s.receive(messageIn);
                  System.out.println("Received:" + new String(messageIn.getData()));
            }
            s.leaveGroup(group);
            }catch (SocketException e){System.out.println("Socket: " + e.getMessage());
            }catch (IOException e){System.out.println("IO: " + e.getMessage());}
         }finally {if(s != null) s.close();}
```

8. **Serialização em Java e XML**:
   - **Serialização Java**: Objetos são convertidos em fluxos de bytes, permitindo que objetos complexos sejam transmitidos via rede. Utiliza informações de versão para garantir compatibilidade.
   - **XML e JSON**: Formatos de serialização padrão, sendo XML mais estruturado (usando esquema XSD) e JSON mais leve e prático para dados sem tipologia rígida.

![JavaRMI](https://github.com/user-attachments/assets/22b27419-4315-4624-802e-b561ca513cbf)

![SerializacaoJava](https://github.com/user-attachments/assets/5f7a88fe-669f-4da2-ab30-671505e724e9)

![Java Reflection](https://github.com/user-attachments/assets/eec9f790-8cef-4802-a8de-1f8dd1deb999)

![RRRO](https://github.com/user-attachments/assets/d80de93f-8226-4e41-b639-941846b5e05b)

![XML](https://github.com/user-attachments/assets/0f6e765d-5af7-4e7b-93e2-63604eae1e0c)

![XML2](https://github.com/user-attachments/assets/ed6431a8-9b48-41ad-ba2f-4cfa59cbd27e)

![JSON](https://github.com/user-attachments/assets/e10bc024-c4e4-46c1-b96f-99ef79d1bf79)

9. **Peer-to-Peer (P2P) e Redes Virtuais**:
   - **P2P**: Modelo onde cada nó pode atuar como cliente e servidor, proporcionando uma arquitetura distribuída simétrica. Em P2P estruturado, como DHT, cada item de dados tem um índice único.
   - **Redes Virtuais (Overlay)**: Camada lógica criada sobre uma rede física, usada para melhorar segurança e qualidade de serviço (QoS), como no caso de redes para VoIP.




10. **Casos de Uso e Tecnologias Relacionadas**:
    - **Exemplo Skype**: Rede overlay P2P para VoIP, onde super-nós auxiliam na escalabilidade e acessibilidade.

![Skype](https://github.com/user-attachments/assets/2f8a0164-b7ed-4c04-ad8b-f88ac5a3881c)


   - **MPI (Message Passing Interface)**: Framework para comunicação em computação de alto desempenho, com opções bloqueantes e não bloqueantes para envio e recepção de mensagens entre processos.

![MPI](https://github.com/user-attachments/assets/c8d05a7a-34a0-4961-8ab4-6de90f893321)



---


















# 4. Objetos Distribuídos e Invocação Remota

1. **Introdução a Objetos Distribuídos**:
   - Em sistemas distribuídos, a invocação remota permite que um processo execute operações em outro processo. Os modelos principais incluem:
     - **RPC (Remote Procedure Call)**: O cliente executa um procedimento no servidor.
     - **RMI (Remote Method Invocation)**: Um objeto pode invocar métodos de outro objeto remotamente, usando Java RMI ou CORBA.
     - **Modelo baseado em eventos**: Paradigma em que objetos recebem notificações de eventos que ocorrem noutros objetos.

2. **Middleware e Abstrações**:
   - O middleware abstrai a complexidade da localização e dos protocolos de comunicação, garantindo a independência do hardware e do sistema operativo. CORBA é um exemplo de middleware que permite comunicação entre clientes e servidores escritos em diferentes linguagens através de uma Interface Definition Language (IDL).

3. **Interfaces e IDL (Interface Definition Language)**:
   - Interfaces são essenciais para especificar métodos acessíveis para comunicação entre módulos. Em RMI, a interface remota define métodos invocáveis remotamente, enquanto no RPC, a "service interface" descreve os procedimentos disponíveis.

![CORBA-IDL](https://github.com/user-attachments/assets/1b07a497-3041-4382-a02c-48adb33c3bfd)


4. **Modelo de Objetos Distribuídos**:
   - Em sistemas de objetos distribuídos, os objetos podem estar em processos locais ou remotos. Um **Objeto Remoto** possui uma referência remota única, necessária para invocação remota. 
   - **Interface Remota**: Define os métodos que podem ser chamados remotamente, permitindo que clientes executem operações no servidor.

![localVSremota](https://github.com/user-attachments/assets/a7407f40-4151-40b7-be95-dc4466861507)

![localVSremota2](https://github.com/user-attachments/assets/9b6145eb-5c1f-4f85-9500-da6d0f84d320)

5. **Semântica de Invocação em RMI**:
   - RMI garante confiabilidade usando:
     - **Maybe**: Pode ocorrer falha de omissão.
     - **At-least-once**: Tenta reexecutar em caso de falhas.
     - **At-most-once**: Garante execução única, utilizando mecanismos como o histórico para evitar duplicações.

![Invocacao](https://github.com/user-attachments/assets/4f6175a7-1ee6-4584-83e4-6047c7915575)



6. **Componentes de RMI**:
   - RMI inclui vários componentes:
     - **Proxy**: Facilita a invocação remota, realizando marshalling de dados e aguardando a resposta.
     - **Dispatcher**: Seleciona o método correto no servidor.
     - **Skeleton**: Implementa a interface remota, fazendo o unmarshalling dos argumentos e retornando os resultados.

![ProxyeSkeleton](https://github.com/user-attachments/assets/a8f4eb7a-6226-4e47-a4bd-19a7420105c7)


7. **Criação e Ativação de Objetos Remotos**:
   - Objetos remotos podem ser **ativos** (sempre disponíveis) ou **passivos** (ativados sob demanda). Servidores geram uma nova thread para cada invocação remota para evitar atrasos.

![criados](https://github.com/user-attachments/assets/ad2999d3-b7f9-4119-a865-429942d107bd)


8. **Garbage Collection Distribuído (GC)**:
   - GC distribuído coordena com o GC local, monitorando proxies e referências. Quando um cliente liberta um objeto remoto, o servidor é notificado para remover a referência e libertar recursos.

9. **RPC (Remote Procedure Call)**:
   - Em RPC, o "stub" do cliente realiza marshalling para enviar uma requisição ao "stub" do servidor. As chamadas são geralmente síncronas, mas podem utilizar diferentes protocolos de resposta e confirmação, dependendo da confiabilidade desejada.

![RPC](https://github.com/user-attachments/assets/653f24e2-ec2c-4150-b85b-f5aba07f692c)


10. **Notificações de Eventos e Paradigma Publish-Subscribe**:
    - Eventos em SD podem acionar notificações em outros objetos interessados, usando o modelo **publish-subscribe**. Neste paradigma, objetos subscrevem notificações de interesse e recebem atualizações de modo assíncrono.

![Publish-Subscibe](https://github.com/user-attachments/assets/53bfb35b-8eef-44ff-be68-06f8b5094126)

![notificacaoEventos](https://github.com/user-attachments/assets/ee59e93a-0b6e-4fe3-ac15-c0fbb30d6be4)



11. **Java RMI e Jini**:
    - **Java RMI** facilita a invocação remota, permitindo a passagem de objetos entre JVMs, e inclui mecanismos para gestão de segurança e registros (RMI registry).
    - **Jini** expande o RMI para suportar eventos distribuídos, permitindo notificações entre JVMs distintas.

![RMI](https://github.com/user-attachments/assets/59776d24-226c-4893-8e7b-953bd9253822)

![RMIclassNaming](https://github.com/user-attachments/assets/dd876cf2-093c-44b2-88ad-6f2778638752)

![servidor](https://github.com/user-attachments/assets/4d851708-a26a-4e28-8890-96fc07b3cf84)

![Servant](https://github.com/user-attachments/assets/e26e93d0-9e0f-4d3e-93c1-ee1a5bd8409e)

![cliente](https://github.com/user-attachments/assets/d3f3aa99-7822-4dfa-b51d-6548e18c0bbe)


12. **CORBA**:
    - O **CORBA (Common Object Request Broker Architecture)** permite integração entre diferentes linguagens. Inclui um **Object Adapter** para gerir interfaces e um ORB (Object Request Broker) que intermedia solicitações entre cliente e servidor.

![CORBA](https://github.com/user-attachments/assets/d3476761-5480-4920-9b0f-c0f592538e41)


13. **Paralelismo com Threads em RMI**:
    - RMI suporta multithreading, otimizando a execução de tarefas paralelas e reduzindo a troca de contexto. Threads em nível de utilizadores são eficientes, mas threads em nível de kernel são necessários para lidar com operações bloqueantes e eventos externos.

![paralelismo](https://github.com/user-attachments/assets/2f04ab59-b929-4077-84c7-d50e90a99ea6)


---













# 2ª freq 👇
# 5. Web Services - Arquitetura REST - Microsserviços

1. **Web Services**:
   - Os Web Services permitem a comunicação estruturada entre cliente e servidor, suportando interoperabilidade entre linguagens diferentes. Utilizam APIs para comunicação e trocam mensagens em XML (ou JSON) sobre HTTP, com identificação por URI (URL ou URN).
   - **Descrição do Serviço**: A IDL usada é a WSDL (Web Services Description Language) que define métodos, protocolos e localização.
   - **SOAP (Simple Object Access Protocol)**: Protocolo de mensagens sobre HTTP que encapsula dados em XML. SOAP permite comunicação confiável e independente de firewalls, mas é pesado devido ao uso de XML.

![camada](https://github.com/user-attachments/assets/0ca71d47-0a86-41c4-a717-81695ca06f9b)

![SOAP](https://github.com/user-attachments/assets/8c941ec0-9b13-4be0-b801-1eac69f39732)



2. **Arquitetura e Segurança dos Web Services**:
   - Utilizam UDDI (Universal Description Discovery and Integration) para descoberta e integração de serviços em runtime.

![arquitetura](https://github.com/user-attachments/assets/54fa0c9d-203d-4ddc-9f6f-ea6a0ffa82a9)

   - **Segurança XML**: Inclui assinaturas e criptografia de dados no XML, com conversão para um formato canónico para garantir autenticidade e integridade dos dados, mesmo após a transmissão.




3. **GRID Computing e Cloud Computing**:
   - **GRID Computing**: Voltado para colaboração e uso de recursos distribuídos em larga escala, como processamento de dados científicos. Exemplo: LHC Computing Grid (CERN).
   - **Cloud Computing**: Proporciona acesso escalável a recursos como armazenamento e computação pela internet. O uso de virtualização e a alocação dinâmica de recursos são comuns, com exemplos incluindo Amazon AWS e Microsoft Azure.

![GRIDeCLOUD](https://github.com/user-attachments/assets/358bf568-76a8-4452-97ef-46ecd2d15c49)

![CLOUD](https://github.com/user-attachments/assets/f5daa956-58be-4333-95b5-07f24ea93c27)


4. **Arquitetura REST (Representational State Transfer)**:
   - REST é um modelo de arquitetura para comunicação em sistemas distribuídos, onde cada recurso é identificado por um URI. Baseia-se em operações HTTP padrão: **GET** (consultar), **POST** (criar), **PUT** (atualizar) e **DELETE** (remover).
   - Em comparação com SOAP, REST é mais leve, flexível (suporta JSON e XML) e ideal para aplicações que precisam de escalabilidade e simplicidade.

![REST](https://github.com/user-attachments/assets/bba8d54c-88ed-499f-8c0b-3b07b391e1cb)



5. **Microsserviços**:
   - Os Microsserviços são uma abordagem de desenvolvimento onde uma aplicação é dividida em pequenos serviços independentes, cada um com uma função específica e comunicação por APIs.
   - Comparados a sistemas monolíticos, os microsserviços oferecem modularidade, agilidade e escalabilidade, permitindo que cada componente seja desenvolvido, implantado e escalado de forma independente.

![Microsservicos](https://github.com/user-attachments/assets/ba1866d2-3026-4e09-9d60-60083f81e712)


---











#Confirmar a partir daqui
# 6. Cloud Computing - Computação em Nuvem

1. **Definição e Características**:
   - A computação em nuvem permite o uso de recursos computacionais (hardware e software) como um serviço, acessível pela internet. A definição do NIST (Instituto Nacional de Padrões e Tecnologia dos EUA) caracteriza a nuvem como um modelo de acesso on-demand a recursos de TI compartilhados, escaláveis e com baixa necessidade de intervenção humana.
   - **Principais características** incluem:
     - Autoatendimento sob demanda.
     - Acesso em rede com alta largura de banda.
     - Pooling de recursos (carregamento antecipado de uma bateria de recursos) para múltiplos clientes.
     - Elasticidade para escalar recursos conforme necessário.
     - Mensurabilidade e controle do uso de recursos.

![caracteristicasFundamentais](https://github.com/user-attachments/assets/d58abbba-18d5-4407-b805-61648be543d0)


2. **Modelos de Implantação e Serviço**:
   - **Modelos de Implantação**:
     - **Pública**: Acesso aberto ao público.
     - **Privada**: Para uma única organização.
     - **Comunitária**: Partilhado por várias organizações com interesses comuns.
     - **Híbrida**: Combinação de nuvens públicas e privadas com portabilidade de dados.

   - **Modelos de Serviço**:
     - **SaaS (Software como Serviço)**: Aplicações acessíveis pela web, sem necessidade de gestão da infraestrutura pelo utilizador (ex.: Gmail).
     - **PaaS (Plataforma como Serviço)**: Plataforma para desenvolver e implantar aplicações.
        - **Utilizador:**
        - Tem controlo sobre a aplicação implantada, e eventualmente algumas configurações do respetivo ambiente de execução;
        - Não gere nem controla a infraestrutura subjacente (rede, servidores, sistema operativo, hardware...).
        - **Não adequado se:**
        - A aplicação tem de ser portável;
        - São usados linguagens de programação proprietárias;
        - Há requisitos especiais para hardware e software.

   

     - **IaaS (Infraestrutura como Serviço)**: Acesso a infraestrutura virtual para executar sistemas e aplicações, o utilizador não controla a infraestrutura subjacente, mas pode controlar o Sistema Operativo, opções de armazenamento, aplicações, e poderá eventualmente ter acesso a configurações de ambiente sobre a rede.
      - **Os serviços disponibilizados em IaaS incluem:**
      - server hosting, Web servers, storage, computing hardware, operating systems, virtual instances, load balancing, Internet access, and bandwidth provisioning.

3. **Benefícios e Desafios**:
   - **Benefícios**: Redução de custos iniciais, flexibilidade, escalabilidade e partilha de recursos para colaboração e análise de dados. A elasticidade permite responder rapidamente a variações na carga.
   - **Desafios**: Incluem a disponibilidade de serviço, a fidelidade do cliente a um fornecedor específico, segurança de dados, gargalos de transferência de dados e imprevisibilidade de desempenho devido à partilha de recursos.

![CloudComputing](https://github.com/user-attachments/assets/fb0d978c-c2a2-4c4f-b61f-4a04036cfac7)

![atividadesRelacionadas](https://github.com/user-attachments/assets/b2673eab-4afc-45ee-b314-b2f3eda6e537)


![atividadesRelacionadas2](https://github.com/user-attachments/assets/2724d0a4-df68-43b5-930a-5a6416062a6a)




4. **Questões Éticas e Privacidade**:
   - A computação em nuvem levanta preocupações éticas devido ao armazenamento de dados em múltiplas localizações e ao controle cedido a terceiros. Isso pode aumentar o risco de acesso não autorizado e a complexidade na definição de responsabilidades em caso de problemas.
   - **Desperimetrização**: Os dados ultrapassam fronteiras organizacionais e nacionais, o que torna difícil a definição de fronteiras para a responsabilidade e segurança.

5. **Segurança e Vulnerabilidades**:
   - A nuvem está sujeita a ameaças, como ataques DDoS e falhas de infraestrutura que podem afetar a continuidade de serviços essenciais. Exemplos incluem falhas causadas por ataques ou desastres naturais que impactam grandes provedores de nuvem como Google e Amazon.

---




















# 7. Virtualização e Contentores (Containers)

### 1. Introdução à Virtualização
   - **Virtualização** é uma tecnologia que cria uma interface simulada para recursos físicos (como CPU, memória, disco), permitindo múltiplas instâncias isoladas. Esse conceito é essencial para a computação em nuvem, simplificando a gestão de recursos e melhorando a segurança e desempenho através do isolamento dos serviços que compartilham a mesma infraestrutura.
   - **Vantagens** incluem:
     - Migração de cargas de trabalho para otimização de recursos.
     - Criação de ambientes familiares para os utilizadores, independentemente do hardware.

![motivacao](https://github.com/user-attachments/assets/b871e0a7-811d-4f63-b212-ee11bf70d435)


### 2. Técnicas e Funções de Virtualização
   - **Multiplexing**: permite que um recurso físico (como um processador) seja dividido entre várias tarefas.
   - **Agregação**: combina vários recursos físicos em um recurso virtual único, como em RAID.
   - **Emulação**: transforma um tipo de hardware em outro para compatibilidade, como discos atuando como memória RAM.
   - **Camadas (Layering)**: a organização por camadas (hardware, sistema operativo, aplicações) simplifica o design e a implementação de sistemas complexos.

![interfaces](https://github.com/user-attachments/assets/8630abf6-29bc-44e1-b785-57d2f0d1a6c2)
![applications](https://github.com/user-attachments/assets/b259d5c3-b152-4932-968e-338402e65585)



### 3. Hypervisores e Tipos de VMM (Virtual Machine Monitor)
   - O **VMM** permite que várias VMs (máquinas virtuais) compartilhem a mesma plataforma de hardware. Ele gere os recursos, intercepta instruções privilegiadas e controla a memória virtual para garantir segurança e desempenho.
   - **Hypervisor Tipo 1** (bare-metal): Corre diretamente no hardware e é mais eficiente (ex.: VMware ESX).
   - **Hypervisor Tipo 2**: Corre sobre um sistema operativo anfitrião e é mais flexível (ex.: VirtualBox).
   - Os VMMs monitoram o uso de recursos e evitam a degradação de desempenho ajustando dinamicamente a alocação de recursos.

### 4. Máquinas Virtuais (VMs)
   - **Tipos de VMs**:
     - **Process VM**: Proporciona um ambiente virtual para um processo específico.
     - **System VM**: Suporta um sistema operativo completo, permitindo múltiplos processos de utilizador.
     - **VM tradicional**: Corre diretamente no hardware e oferece isolamento robusto.
     - **VM híbrida**: Compartilha hardware com um sistema operativo anfitrião.
   - **Isolamento e Segurança**: As VMs fornecem um ambiente seguro e isolado, essencial para garantir QoS (Qualidade de Serviço) em sistemas compartilhados.

![VMs](https://github.com/user-attachments/assets/6c5344fd-5a67-496e-abc5-81d8dd642cc7)


### 5. Virtualização Completa vs. Paravirtualização
   - **Virtualização Completa**: O sistema operativo convidado corre sem modificações, como se estivesse no hardware real (ex.: VMware).
   - **Paravirtualização**: O sistema operativo é ajustado para operar com instruções que podem ser virtualizadas, aumentando o desempenho e simplificando a interface (ex.: Xen).

![VplenaEparavavirtualizacao](https://github.com/user-attachments/assets/ff5f5f4e-2433-4408-8dfa-46584706f83d)


### 6. Níveis de Proteção e Virtualização na Arquitetura x86
   - A arquitetura x86 foi projetada com diferentes níveis de privilégio (anéis de proteção). O **hypervisor** força o sistema operativo convidado a operar em níveis menos privilegiados, gerando “interrupções virtuais” para coordenar a execução segura dos processos.
   - Métodos como **ring aliasing** e **compressão de espaços de endereçamento** são usados para manipular a arquitetura x86 e garantir a compatibilidade com VMs.

### 7. Aplicações da Virtualização
   - **Recuperação de Desastres**: VMs podem funcionar como backups prontos para ativação em caso de falha de servidores físicos.
   - **Testes e Treinamento**: A virtualização permite acesso root em ambientes isolados para desenvolvimento e formação.
   - **Espaços de Trabalho Portáteis**: Utilizando VMs para criar ambientes completos que podem ser carregados em dispositivos USB, proporcionando portabilidade.

### 8. Contentores (Containers)
   - **Contentores** oferecem uma forma mais leve de virtualização orientada para aplicações, fornecendo isolamento a nível de sistema operativo. Isso permite que várias aplicações coexistam num único sistema operativo anfitrião.
   - **Vantagens**:
     - Maior densidade de aplicações em um mesmo servidor.
     - Rápido tempo de inicialização e maior flexibilidade para definir ambientes de execução.
   - **Desafios**: O compartilhamento da infraestrutura pode gerar problemas de desempenho e esgotamento de recursos, mas, dependendo do caso, containers e VMs podem ser usados conjuntamente para maximizar eficiência.

![servidoresAosCOntainers](https://github.com/user-attachments/assets/ad2c0d00-e412-42f6-837f-6f60d9dc7497)


### 9. Ferramentas de Orquestração e Exemplos
   - **Orquestração de Containers**: Ferramentas como Kubernetes facilitam na gestão de grandes volumes de containers, automatizando implantação, escalonamento e operação.
   - **Exemplos de Ferramentas de Containers**:
     - **Docker**: Ferramenta popular para a criação, gestão e distribuição de containers.
     - **LXC e LXD**: Oferecem ambientes de containers leves no kernel Linux.
     - **Windows Server Containers**: Alternativa para ambientes Microsoft.

---

3ª freq 👇

---

# 8. Cloud Computing e padrões na computação distribuída


### **Computação em Nuvem: Benefícios e Desafios**

**Benefícios:**
- **Económicos:** Reduz investimento inicial e custo operacional, adotando um modelo "pay-as-you-go".
- **Conveniência e Desempenho:** Proporciona infraestrutura "just-in-time" e facilita o aproveitamento de paralelismo, reduzindo o tempo de execução de aplicações intensivas em cálculo e dados.

**Desafios:**
- **Gestão de Desempenho:** Garantias de desempenho são complexas, especialmente sob cargas elevadas.
- **Fiabilidade:** Sistemas com muitos servidores enfrentam falhas inevitáveis.
- **Latência e Largura de Banda:** Variabilidade afeta a consistência.
- **Data Logging:** Equilíbrio entre a verbosidade dos logs e a identificação de erros sem comprometer o desempenho.



### **Modelos de Aplicação e Arquitetura**

1. **Categorias de Aplicações:**
   - **Stream Processing Pipelines:** Processamento contínuo de dados.
   - **Batch Processing Systems:** Execução em lotes para análises complexas.
   - **Web Applications:** Interativas e centradas no utilizador.

![DataPipelines](https://github.com/user-attachments/assets/0886cd7b-5c57-4bf4-b4eb-56b746056d39)

2. **Arquitetura:**
   - **Base Cliente-Servidor:** Stateless servers para independência de pedidos.
   - **Comunicação:**
     - RPCs, SOAP (XML/JSON), REST (independente de plataformas).




### **Padrões de Fluxo de Execução Distribuída**

1. **Padrões Clássicos:**
   - Sequência, AND/XOR split, Synchronization, Multiple Merge.
   - Deferred Choice (decisão em tempo de execução).
   - Elasticidade para ajustar recursos dinamicamente.

![workflow](https://github.com/user-attachments/assets/2f151d8b-971a-42cc-9f7e-e9ed793595c4)

![image](https://github.com/user-attachments/assets/bd99244b-80b2-4425-9f68-2e37fa1d0452)

   
2. **Distribuição de Carga:**
   - Escalabilidade através de balanceamento dinâmico entre front-end e back-end.



### **MapReduce: Conceito e Filosofia**

1. **Abordagem:**
   - **Fase Map:** Segmentação e processamento de dados em paralelo.
   - **Fase Reduce:** Combinação dos resultados intermediários.
   - Usa **pares chave-valor** para organizar dados.

![image](https://github.com/user-attachments/assets/6bc97648-3919-4eeb-8556-3c4c3c21e5ab)

![image](https://github.com/user-attachments/assets/9a7a5a7a-261d-47b1-9e97-f94df6e8ae1d)

![image](https://github.com/user-attachments/assets/79c09355-fb7b-4d59-a448-838b3ff7fec0)

![image](https://github.com/user-attachments/assets/4fe504f1-c52f-4415-b8ee-6fc518ede8e7)

![image](https://github.com/user-attachments/assets/7f371905-d665-4ccf-b1ff-27c498a42a24)



2. **Exemplo - GrepTheWeb:**
   - Aplicação para pesquisar padrões em grandes volumes de dados distribuídos.



### **Apache Hadoop: Implementação Prática**

- **Framework Open-Source:** Baseada no modelo MapReduce.
- **Componentes Principais:**
  - HDFS (sistema de ficheiros distribuído).
  - YARN (gestão de tarefas e recursos do cluster).
  - Ferramentas adicionais: Hive, Pig, Cassandra.


![image](https://github.com/user-attachments/assets/3a864495-d7b9-447a-afbc-551552317367)

![image](https://github.com/user-attachments/assets/86fc0c9d-a571-43a6-8f9e-c51ceb26c67f)


### **Aplicações Científicas e Voluntárias**

- **Ciência e Engenharia:** Foco na recolha, gestão e análise de grandes volumes de dados, com suporte de paradigmas cloud.
- **Computação Voluntária:** Utilização de recursos descentralizados para projetos como SETI@Home e Folding@Home.














---


# 9. Serviços de Nomes e de Diretoria

### **Conceitos Fundamentais dos Serviços de Nomes**
Os **serviços de nomes** desempenham um papel crucial nos sistemas distribuídos, permitindo identificar recursos (computadores, serviços, utilizadores, etc.) através de nomes intuitivos. 

1. **Estruturas e Operações Básicas:**
   - **Nomes Legíveis:** Ex.: URLs ou hostnames.
   - **Binding:** Associação entre um nome e os atributos do objeto.
   - **Resolver um Nome:** Processo de obter atributos associados a um nome, como transformar "www.example.com" num endereço IP.

![conceitos](https://github.com/user-attachments/assets/85a377fd-a1bf-48b3-b7b8-5125368a2be7)


2. **Tipos de Nomes:**
   - **Nomes Compostos:** Estruturas hierárquicas (e.g., URLs como `http://example.com/page.html`).
   - **URN (Uniform Resource Name):** Identificador persistente, que continua válido mesmo que o objeto mude de localização.

![nomesCompostos](https://github.com/user-attachments/assets/147ef3d5-c85b-4533-8b68-cda67fc04177)

![uri](https://github.com/user-attachments/assets/ca5c71cc-dd11-4d37-89c5-1de936a882ea)

![traducao](https://github.com/user-attachments/assets/177bbc32-ba95-4c53-89c8-940fdea02903)


3. **Requisitos Gerais:**
   - Escalabilidade para lidar com um número arbitrário de nomes.
   - Alta disponibilidade e tolerância a falhas.
   - Isolamento de falhas: falhas locais não devem impactar o sistema global.



### **Estruturas de Serviços de Nomes**
1. **Espaço de Nomes:**
   - Organização hierárquica, onde nomes refletem uma estrutura lógica (e.g., DNS com sufixos `.pt`, `.org`, etc.).
   - Suporte a aliases para nomes alternativos, promovendo transparência.

2. **Resolução de Nomes:**
   - **Navegação Iterativa:** O cliente consulta vários servidores sequencialmente.
   - **Navegação Recursiva:** Um servidor consulta outros em nome do cliente.

![iterativa](https://github.com/user-attachments/assets/8e6794f0-8e95-40b6-a6b5-dbe21cdd6c5e)

![recursiva](https://github.com/user-attachments/assets/728aea25-82ac-46a2-8d97-079613e7a821)



3. **Caching e Replicação:**
   - Reduz a latência e melhora o desempenho, armazenando respostas frequentemente usadas.

---

### **DNS (Domain Name System)**
O DNS é o serviço de nomes mais amplamente utilizado. Foi projetado para resolver nomes de domínio em atributos como endereços IP.


1. **Funcionamento:**
   - Divide o espaço de nomes em domínios hierárquicos, administrados autonomamente (e.g., `.com`, `.pt`).
   - Realiza queries como:
     - **Hostname Resolution:** Nome para IP.
     - **Reverse Lookup:** IP para nome.


![DNS](https://github.com/user-attachments/assets/efc03b78-9bee-48c2-8c5e-2a3cc0092aa3)

![DNS2](https://github.com/user-attachments/assets/1ae26526-7bde-48bc-8558-97bd80e7a569)

![DNS3](https://github.com/user-attachments/assets/b89f5c35-dd2e-4be1-a22b-6a31c5b2d97f)

![DNS4](https://github.com/user-attachments/assets/33f094f9-2b83-4558-a283-fc1d9121caf0)


2. **Estratégias de Escalabilidade:**
   - Uso de partição hierárquica.
   - Replicação e cache para reduzir gargalos.

3. **Outras Aplicações:**
   - **Load Balancing:** Distribuição de carga usando round-robin em múltiplos servidores.
   - **Registo de Recursos:** Tipos de registo incluem `A` (endereço IP), `MX` (servidor de e-mail), e `CNAME` (nome canónico).


### **Serviços de Diretoria**
Os serviços de diretoria diferem dos serviços de nomes ao permitir consultas por atributos.

1. **Comparação com Serviços de Nomes:**
   - Serviços de nomes funcionam como "páginas brancas" (busca pelo nome).
   - Serviços de diretoria assemelham-se às "páginas amarelas" (busca por categorias/atributos).

2. **Protocolos e Exemplos:**
   - **X.500:** Base para a estruturação de dados em árvores hierárquicas (DIT - Directory Information Tree).
   - **LDAP (Lightweight Directory Access Protocol):** Versão simplificada do X.500, amplamente usada para autenticação e gestão de acessos.



### **Discovery Services e Redes Espontâneas**
Discovery Services são usados em ambientes de redes dinâmicas para identificar serviços disponíveis automaticamente.

1. **Jini:** Serviço baseado em Java para descoberta de serviços sem configuração manual, usando multicast para comunicação inicial.
2. **Registo de Serviços:** Permite descrever serviços por atributos (e.g., impressoras disponíveis).

![jini](https://github.com/user-attachments/assets/1925f0f9-6148-45c3-b5ad-5b3c0b960bd4)


### **Java e Integração com Serviços de Nomes**
A **Java Naming and Directory Interface (JNDI)** fornece uma API para integrar serviços de nomes e diretoria em aplicações Java, permitindo que sistemas heterogéneos sejam geridos de forma uniforme.

![jndi](https://github.com/user-attachments/assets/834cdfa6-93c9-4c3a-8209-ce615f42fc13)




