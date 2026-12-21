# Index 


1. [Introduction to AI](#1-introduction-to-ai)

2. [Probability](#2-probability)

3. [Probability Distributions and Inference by Enumeration](#3-probability-distributions-and-inference-by-enumeration)

4. [Probabilistic Graphical Models and Bayesian Networks](#4-probabilistic-graphical-models-and-bayesian-networks)

5. [D-Separation](#5-d-separation)

6. [Variable Elimination](#6-variable-elimination)

7. [Approximate Inference and Sampling](#7-approximate-inference-and-sampling)

8. [Markov Chains](#8-Markov-Chains)

9. [Hidden Markov Models](#9-hidden-markov-models)
    
10. [Classification and Naïve Bayes](#10-classification-and-naive-bayes)

11. [Machine Learning, Parameter Estimation and Evaluation](#11-machine-learning-parameter-estimation-and-evaluation)

12. [Pandas Crash Course](#12-pandas-crash-course)

13. [Decision Trees and Random Forests](#13-decision-trees-and-random-forests)

14. [Resume of Resume](#14-resume-of-resume)

# 1. Introduction to AI

## 1. Artificial Intelligence

**Artificial Intelligence** is the field of computer science that develops systems capable of performing tasks associated with human intelligence, such as **learning, reasoning, recognizing information, and making decisions**. 

## 2. Traditional AI vs. Modern AI

**Traditional AI:** uses rules manually created by humans, such as `if-else` statements. It is difficult to scale and often performs poorly in new situations.

**Modern AI:** learns patterns directly from data and can generalize to similar unseen cases.

> **Traditional AI = humans write the rules**
> **Modern AI = the system learns the rules from data**

## 3. Main AI fields

* **Machine Learning:** learns from data.
* **Computer Vision:** interprets images and videos.
* **Natural Language Processing:** works with human language.
* **Robotics:** allows machines to interact with the physical world.
* **Deep Learning:** uses artificial neural networks.

## 4. Main AI problems

* **Regression:** predicts continuous numerical values.
* **Classification:** predicts a class or category.
* **Clustering:** groups similar data points.
* **Anomaly detection:** identifies unusual cases, such as fraud.
* **Recognition:** identifies objects in images.
* **Object detection:** identifies objects and their locations.
* **Recommendation:** suggests products, movies, or music.

## 5. Supervised Learning

The model learns from data that already includes the correct answer:

<img width="165" height="72" alt="image" src="https://github.com/user-attachments/assets/96ce4fd8-5d0d-4631-9066-04cafce4823e" />

Examples include classification, regression, and object detection.

> **Supervised learning = labeled data**

## 6. Unsupervised Learning

The model receives data without correct answers and tries to discover patterns or groups by itself.

Examples include clustering, dimensionality reduction, and anomaly detection.

> **Unsupervised learning = unlabeled data**

## 7. Probabilistic Reasoning

Probabilistic reasoning is used when there is **uncertainty**. Instead of giving an absolute answer, the system estimates the probability of an event.

Example:

<img width="252" height="67" alt="image" src="https://github.com/user-attachments/assets/65d2c19f-4d3b-43c0-914a-3b7c998a0221" />


It is used in diagnosis, prediction, fraud detection, speech recognition, and robotics.

## Key points to memorize

* **AI:** learning, reasoning, and decision-making.
* **Traditional AI:** manual rules.
* **Modern AI:** learns from data.
* **Regression:** numerical value.
* **Classification:** category.
* **Supervised learning:** labeled data.
* **Unsupervised learning:** unlabeled data.
* **Clustering:** creates groups.
* **Probability:** supports decisions under uncertainty.

















---


















# 2. Probability

[Index](#Index)

## 1. Why Probability Matters

Probability provides a mathematical way to represent **uncertainty**. It is essential in AI methods such as Bayesian networks, Hidden Markov Models, and reinforcement learning. 

## 2. Basic Concepts

### Random experiment

A process with several possible outcomes.

Example: rolling a die.

<img width="214" height="58" alt="image" src="https://github.com/user-attachments/assets/ce7b6891-797c-4ff2-8714-0e0dfaa98fdd" />


(\Omega) is the **sample space**, meaning all possible outcomes.

### Event

An event is a subset of the sample space.

Example:

<img width="214" height="58" alt="image" src="https://github.com/user-attachments/assets/d9981236-ef67-455b-b0b5-b2c3d4ff3991" />


Here, (A) is the event of rolling an even number.

### Random variable

A **random variable** assigns a numerical value to each possible outcome.

Example for a coin flip:

<img width="216" height="106" alt="image" src="https://github.com/user-attachments/assets/ef8df03e-7ecd-4ef2-8303-49a3358ad4d7" />


## 3. Probability of an Event

Probability measures how likely an event is:

<img width="206" height="52" alt="image" src="https://github.com/user-attachments/assets/3f8f0c68-5bdb-411f-9c11-311d9d2e5f78" />


For equally likely outcomes:


<img width="344" height="72" alt="image" src="https://github.com/user-attachments/assets/cc2bd7ef-b298-415c-82c8-b0c183205272" />


Important rules:

<img width="297" height="150" alt="image" src="https://github.com/user-attachments/assets/a54c2cba-2198-4d11-9563-fbaca3690e8c" />


## 4. Joint Probability — AND

The joint probability is the probability that **both events occur**:

<img width="156" height="53" alt="image" src="https://github.com/user-attachments/assets/776b02ce-371a-4c6d-a6c5-c65435c4ddfb" />

It may also be written as:

<img width="156" height="53" alt="image" src="https://github.com/user-attachments/assets/118989b5-308d-4c09-9991-3b6602a7da0b" />


Example: rolling a number that is even **and** greater than 3.

## 5. Union — OR

The union is the probability that **at least one event occurs**:

<img width="156" height="53" alt="image" src="https://github.com/user-attachments/assets/d9a91db0-15df-44fe-9725-fedbceb351ef" />


Formula:

<img width="422" height="62" alt="image" src="https://github.com/user-attachments/assets/64ac3a1c-9f65-4e4d-88bd-2e3e1399bb33" />


The intersection is subtracted because it was counted twice.

## 6. Conditional Probability

Conditional probability is the probability of (A), knowing that (B) occurred:

<img width="275" height="84" alt="image" src="https://github.com/user-attachments/assets/588eb0e5-ff04-4abe-824c-339243791282" />


It is read as:

> “Probability of (A) given (B)”

Examples:

<img width="275" height="84" alt="image" src="https://github.com/user-attachments/assets/a022426f-2c2b-4006-9ac4-67f3d943df15" />


## 7. Product Rule

The conditional probability formula can be rearranged:

<img width="345" height="59" alt="image" src="https://github.com/user-attachments/assets/f0561a44-37d7-41b1-b96e-aaf5948f89bf" />


This rule works for both dependent and independent events.

## 8. Independent Events

Two events are independent when one does not affect the probability of the other:

<img width="209" height="46" alt="image" src="https://github.com/user-attachments/assets/a2940e97-7421-46df-b48b-3f6d1c21b489" />


Therefore:

<img width="290" height="56" alt="image" src="https://github.com/user-attachments/assets/5144df6e-55a4-4c6e-97b4-fd485c4c8826" />


Example: the result of one die does not affect the result of another die.

## 9. Dependent Events

Two events are dependent when one affects the probability of the other.

Therefore:

<img width="290" height="56" alt="image" src="https://github.com/user-attachments/assets/7fc125e0-11db-4c51-88c1-8a4697693ed2" />


Use:

<img width="322" height="57" alt="image" src="https://github.com/user-attachments/assets/a520a1a1-50b6-49fa-a7ce-e4f9072c21af" />


Example: drawing two cards without replacement.

## 10. Mutually Exclusive Events

Two events are mutually exclusive when they cannot occur at the same time:

<img width="196" height="60" alt="image" src="https://github.com/user-attachments/assets/8a1e25a0-0f12-413c-a175-c20f0db5522c" />


Therefore:

<img width="196" height="60" alt="image" src="https://github.com/user-attachments/assets/b4cca111-a564-4c33-82f6-01c58f1bb189" />


Mutually exclusive events are **not independent**. If one occurs, the other cannot occur.

## 11. Law of Total Probability

When (B_1,B_2,\dots,B_n) cover all possible cases:

<img width="320" height="79" alt="image" src="https://github.com/user-attachments/assets/bd87743a-7361-4887-abfa-61c9b771a804" />


It calculates the total probability of (A) by considering every possible way in which (A) can happen.

## Key Points to Memorize

<img width="483" height="293" alt="image" src="https://github.com/user-attachments/assets/59640d02-cfcf-45ef-b7f7-86c97ebda227" />
















---










# 3. Probability Distributions and Inference by Enumeration

[Index](#Index)

## 1. Probability Distribution

A **probability distribution** gives the probability of every possible value of a random variable.

For a random variable (X):

<img width="252" height="67" alt="image" src="https://github.com/user-attachments/assets/fb3b671b-3a04-47ee-8986-9cde28583669" />


and:

<img width="252" height="67" alt="image" src="https://github.com/user-attachments/assets/1a079d9e-9e39-4986-b22f-64a7322ff606" />


It can be represented as a vector, table, or graph. 

## 2. Joint Probability Distribution

A **joint probability distribution**, or JPD, gives the probabilities of every possible combination of several variables.

For two variables:

<img width="252" height="67" alt="image" src="https://github.com/user-attachments/assets/612a6588-bbfe-4870-83e1-39fced76679c" />


The sum of all entries must be:

<img width="252" height="67" alt="image" src="https://github.com/user-attachments/assets/d5ea9345-f578-4927-9961-435c1b2b6561" />


The joint distribution contains all the information about the variables and their relationships.

## 3. Independent Variables

When (X) and (Y) are independent:

<img width="252" height="67" alt="image" src="https://github.com/user-attachments/assets/7126a67e-6350-4eaa-a130-8e27d515eedd" />


This means that knowing the value of one variable does not affect the other.

However, independence is uncommon in many real-world problems.

## 4. Dependent Variables

When the variables are dependent, use the product rule:

<img width="280" height="64" alt="image" src="https://github.com/user-attachments/assets/32b52b9c-754d-45a5-a51d-c8c1065011f3" />


Therefore, a joint distribution can be constructed using:

* a marginal distribution;
* a conditional distribution.

For example:

<img width="280" height="64" alt="image" src="https://github.com/user-attachments/assets/bd0d8560-ebf4-4c37-bb74-9f8a075d57d0" />

## 5. Marginalization

**Marginalization** obtains the probability distribution of one variable by summing over the possible values of the other variables.

From (P(X,Y)):

<img width="280" height="64" alt="image" src="https://github.com/user-attachments/assets/8026cf8a-b37c-457e-9184-3483ced66965" />


Similarly:

<img width="280" height="64" alt="image" src="https://github.com/user-attachments/assets/60ec8f49-ef95-4719-9a09-5b60e0ba6fa0" />


> **Marginalization = sum out variables that are not needed.**

## 6. Conditional Probability Distribution

A conditional distribution gives the probabilities of one variable when another variable has a known value.

<img width="319" height="87" alt="image" src="https://github.com/user-attachments/assets/ccbe6a18-5f12-46b2-b98b-e1cb7b919a1d" />


Each conditional distribution must sum to 1:

<img width="319" height="87" alt="image" src="https://github.com/user-attachments/assets/36c9ad59-5a2e-4d93-9b05-048560f08400" />


## 7. Probabilistic Models

A **probabilistic model** is a mathematical representation of an uncertain phenomenon.

It is represented using a joint distribution over its random variables and allows us to answer questions such as:

<img width="275" height="64" alt="image" src="https://github.com/user-attachments/assets/2b21d2af-0bd9-4525-bd42-a302d1ce1e1a" />


This process is called **probabilistic inference**.

## 8. Elements of Inference

An inference problem contains:

* **Query variable:** the variable we want to calculate.
* **Evidence variables:** variables whose values are known.
* **Hidden variables:** variables in the model whose values are unknown.

Example:

<img width="275" height="64" alt="image" src="https://github.com/user-attachments/assets/0e6d66db-eecd-419c-ab4d-ce1ec0634e8f" />


* Query: (C)
* Evidence: (T_1=\text{positive})
* Hidden variable: any remaining variable, such as (T_2)

## 9. Normalization

Instead of directly calculating:

<img width="275" height="64" alt="image" src="https://github.com/user-attachments/assets/b4cd0b80-1bcd-4496-a051-72a8c7a230ae" />


we can calculate the unnormalized values:

<img width="275" height="64" alt="image" src="https://github.com/user-attachments/assets/882cb22e-cf4f-44d4-8175-ed9a2e90d306" />


Then divide each value by their total.

For a vector:

<img width="107" height="62" alt="image" src="https://github.com/user-attachments/assets/bffdf40f-a8b7-4581-8d50-bab20bd56608" />


the normalization constant is:

<img width="145" height="61" alt="image" src="https://github.com/user-attachments/assets/cd0e41fc-3900-42da-ad66-b71942ba95eb" />



and the normalized distribution is:

<img width="146" height="75" alt="image" src="https://github.com/user-attachments/assets/8ec851ed-a18d-4fbd-9069-7e57aeeb4886" />


## 10. Inference by Enumeration

To calculate:

<img width="146" height="75" alt="image" src="https://github.com/user-attachments/assets/2e399c21-1e59-4869-9e0a-d1e5812bc4ea" />


use these steps:

1. Select the rows of the joint distribution matching the evidence.
2. For each value of the query variable, sum out the hidden variables.
3. Normalize the resulting values.
4. Extract the requested probability.

> **Enumeration = select, sum out, normalize.**

## 11. Main Limitation

For (n) variables with (d) possible values each, the joint distribution requires:

<img width="62" height="54" alt="image" src="https://github.com/user-attachments/assets/865f280d-9a38-4825-9e82-8130c6d67c33" />


entries.

For variables with different domain sizes:

<img width="70" height="90" alt="image" src="https://github.com/user-attachments/assets/561fe45b-2484-4697-a1bf-d46e24f5ddbf" />


Therefore, the joint distribution grows **exponentially**, making enumeration impractical for large models.

## 12. Chain Rule

The chain rule expresses a joint probability as a product of conditional probabilities.

For three variables:

<img width="529" height="48" alt="image" src="https://github.com/user-attachments/assets/ac74100d-3e0b-4d60-a965-06f47f90d263" />


Generally:

<img width="528" height="80" alt="image" src="https://github.com/user-attachments/assets/ac6da1ee-0aa8-4404-b1d8-fdeee5b1ce30" />


## Key Points to Memorize

* **Distribution:** probabilities of all values of one variable.
* **Joint distribution:** probabilities of all variable combinations.
* **Marginalization:** sum out unwanted variables.
* **Conditional distribution:** probabilities given evidence.
* **Inference:** draw conclusions from evidence.
* **Query:** what we want to know.
* **Evidence:** what is known.
* **Hidden variables:** unknown variables that must be summed out.
* **Normalization:** divide values so they sum to 1.
* **Enumeration:** select, sum out, normalize.
* **Problem:** joint distributions grow exponentially.
* **Chain rule:** builds a joint probability from conditional probabilities.



















---














# 4. Probabilistic Graphical Models and Bayesian Networks

[Index](#Index)

## 1. Problem with Joint Probability Distributions

A **Joint Probability Distribution (JPD)** represents every possible combination of a set of random variables.

For (n) variables with (d) possible values each, it requires:

<img width="49" height="45" alt="image" src="https://github.com/user-attachments/assets/cdfbda5a-2db8-4d0f-a083-556a0d63abaf" />


entries.

Therefore, the JPD grows **exponentially** and becomes impractical for models with many variables. 

## 2. Simplifying a Probabilistic Model

A model can be simplified by assuming that:

* some variables are not relevant;
* some variables are independent;
* some variables are conditionally independent.

These assumptions reduce complexity, but they may introduce some error.

> **Goal: balance simplicity and accuracy.**

## 3. Independence

Two variables (A) and (B) are independent when one does not affect the other:

<img width="105" height="50" alt="image" src="https://github.com/user-attachments/assets/ccfbccc4-c5b9-4a71-87ae-343f68f6c03e" />


Therefore:

<img width="248" height="51" alt="image" src="https://github.com/user-attachments/assets/81aa7143-94b2-4700-85e1-ef103b3c8234" />


Independence greatly simplifies the model, but it is often an unrealistic assumption.

## 4. Conditional Independence

Two variables may become independent when another variable is known.

(A) and (B) are conditionally independent given (C) when:

<img width="201" height="46" alt="image" src="https://github.com/user-attachments/assets/03b6e81c-0860-4bd6-8c99-7c5cf6ae6d4b" />


This means:

<img width="363" height="52" alt="image" src="https://github.com/user-attachments/assets/6a3c4add-7c9d-41ff-b1a3-55b840f545e1" />


Equivalently:

<img width="363" height="52" alt="image" src="https://github.com/user-attachments/assets/15f47286-a552-4e75-bb5e-d027d7e9ab37" />


Once (C) is known, knowing (B) gives no additional information about (A).

## 5. Conditional Independence Example

Suppose:

* (C): cloudy;
* (R): rain;
* (W): wet streets.

If clouds and wet streets are conditionally independent given rain:

<img width="217" height="45" alt="image" src="https://github.com/user-attachments/assets/57d81050-fc5e-49a5-995b-e8dc6fd8d60c" />


then:

<img width="282" height="50" alt="image" src="https://github.com/user-attachments/assets/c80e994b-02c0-4c58-aee7-571f7ecdaab0" />


and the joint distribution becomes:

<img width="422" height="49" alt="image" src="https://github.com/user-attachments/assets/6dd51377-20cb-41cd-826b-4484bfab6cb5" />


Conditional independence removes unnecessary dependencies.

## 6. Chain Rule and Simplification

The chain rule states:

<img width="636" height="53" alt="image" src="https://github.com/user-attachments/assets/d8f61b59-8ba2-45b8-81d6-62df03342ab1" />


Without independence assumptions, some conditional tables become very large.

Conditional independence allows terms such as:

<img width="142" height="49" alt="image" src="https://github.com/user-attachments/assets/4246fb8c-e14e-48e5-8f68-2e12b886e666" />


to be simplified to:

<img width="142" height="49" alt="image" src="https://github.com/user-attachments/assets/d7a04f29-5c86-4046-989f-7a15c5fae071" />


when:

<img width="142" height="49" alt="image" src="https://github.com/user-attachments/assets/d2d3ce74-8c4d-4707-80ec-22acd1cbbcb8" />


## 7. Probabilistic Graphical Models

A **Probabilistic Graphical Model (PGM)** combines probability theory and graphs to represent relationships between random variables.

Common PGMs include:

* Bayesian Networks;
* Markov Networks;
* Hidden Markov Models.

Instead of storing one enormous JPD, a PGM stores a graph and several smaller probability tables.

## 8. Bayesian Networks

A **Bayesian Network**, also called a **belief network**, is a type of probabilistic graphical model.

It is a **Directed Acyclic Graph (DAG)**:

* nodes represent random variables;
* directed edges represent direct dependencies;
* each node has a probability distribution conditioned on its parents.

Example:

<img width="142" height="49" alt="image" src="https://github.com/user-attachments/assets/bbfc8f9f-3150-4063-822b-61a7f6263303" />


means that the probability distribution of (X_2) depends directly on (X_1).

## 9. Directed Acyclic Graph

A DAG is:

* **directed:** edges have a direction;
* **acyclic:** it contains no directed cycles.

The arrows can often be interpreted approximately as going from a cause to an effect, although this is not always guaranteed.

## 10. Bayesian Network Factorization

In a Bayesian Network, the joint probability distribution is obtained by multiplying the probability of every node conditioned on its parents:

<img width="445" height="95" alt="image" src="https://github.com/user-attachments/assets/489bd96f-aa26-4d00-b6b4-25e43354a8cf" />


Example with treasure location (T) and two detectors:

<img width="447" height="66" alt="image" src="https://github.com/user-attachments/assets/4785677e-45ad-4545-b8a2-0d98a2885781" />


This assumes:

<img width="169" height="64" alt="image" src="https://github.com/user-attachments/assets/26cc1e0a-d467-4c8d-9981-fd0671211ec5" />


## 11. Building a Bayesian Network

The main steps are:

1. Choose the relevant random variables.
2. Determine dependencies and conditional independencies.
3. Draw the directed acyclic graph.
4. Define the probability distribution of each node given its parents.

Different assumptions can produce different valid models.

## 12. Main Limitation

A Bayesian Network is an **approximation of reality**.

Its quality depends on:

* the selected variables;
* the dependencies represented;
* the independence assumptions;
* the accuracy of its probability tables.

> **The model is only as good as its assumptions.**


<img width="611" height="551" alt="image" src="https://github.com/user-attachments/assets/433a11ed-1ae9-4763-8b50-27fe90bb7526" />


















---


















# 5. D-Separation

[Index](#Index)

## 1. Purpose of D-Separation

**D-Separation** is a graphical criterion used in Bayesian Networks to determine whether two variables are conditionally independent given some observed variables.

It helps to:

* identify independence assumptions;
* simplify probabilistic models;
* remove irrelevant variables;
* make inference more efficient. 

## 2. Bayesian Network Recap

A Bayesian Network is a **Directed Acyclic Graph (DAG)** where:

* nodes represent random variables;
* arrows represent direct dependencies;
* each node has a probability distribution conditioned on its parents.

The joint distribution is:

<img width="465" height="75" alt="image" src="https://github.com/user-attachments/assets/a0a7169b-b4ab-443c-8290-e6c5b1e03668" />

## 3. Conditional Independence in Bayesian Networks

A node is conditionally independent of other non-relevant variables once its parents are known.

<img width="168" height="50" alt="image" src="https://github.com/user-attachments/assets/a8139832-f0f1-4a13-94f3-0dcaf68f740b" />

means:

<img width="265" height="54" alt="image" src="https://github.com/user-attachments/assets/59d16860-9133-469d-89b9-b91c4dea6344" />


Knowing (Y) provides no additional information about (X) when (Z) is already known.

## 4. Paths and Information Flow

To determine whether two nodes are independent:

1. Find every path between them, ignoring arrow direction.
2. Check whether each path is active or blocked.
3. If all paths are blocked, the variables are conditionally independent.
4. If at least one path is active, independence cannot be guaranteed.

> **All paths blocked = D-separated.**

## 5. Causal Chain

Structure:

<img width="265" height="54" alt="image" src="https://github.com/user-attachments/assets/ed330a4c-f62f-4483-8bad-c53b13f39f5f" />


Without observing (Y), the path is active, so (X) and (Z) may be dependent.

If (Y) is observed, the path becomes blocked:

<img width="265" height="54" alt="image" src="https://github.com/user-attachments/assets/9eaa44fe-fed6-40f8-b468-c9115286f925" />

Example:

<img width="265" height="54" alt="image" src="https://github.com/user-attachments/assets/1c8aab6e-39e7-499c-b5d6-a1ded6bb120f" />


Knowing whether it is raining makes “Cloudy” irrelevant for predicting “Wet”.

## 6. Common Cause

Structure:

<img width="265" height="54" alt="image" src="https://github.com/user-attachments/assets/a6408fc0-39b7-4da8-b461-50d224a8f503" />


(Y) is a common cause of (X) and (Z).

Without observing (Y), (X) and (Z) may be dependent.

If (Y) is observed, the path becomes blocked:

<img width="265" height="54" alt="image" src="https://github.com/user-attachments/assets/2640ca2b-d897-48b2-89df-bf169b076acf" />


Example:

<img width="387" height="55" alt="image" src="https://github.com/user-attachments/assets/a5d4eaff-91db-4f1f-8ed2-eb8ad021d019" />


Once we know whether it is sunny, eating ice cream gives no extra information about wearing sunglasses.

## 7. Common Effect or Collider

Structure:

<img width="168" height="52" alt="image" src="https://github.com/user-attachments/assets/61c9fd81-5347-4b18-b5d7-b95998b0b8c1" />


(Y) is a **collider** or **common effect**.

Without observing (Y), the path is blocked:

<img width="168" height="52" alt="image" src="https://github.com/user-attachments/assets/3a0e9a0f-bc35-4e53-bd6c-b97e53aba33f" />


However, observing (Y), or one of its descendants, opens the path and makes (X) and (Z) dependent.

Example:

<img width="410" height="53" alt="image" src="https://github.com/user-attachments/assets/ba05654d-a0d9-4ee9-a212-424e3323350b" />


Initially, oversleeping and a bus breakdown may be independent. Once we know someone was late, evidence for one cause affects the probability of the other.

## 8. Active and Inactive Trails

For a triplet of nodes:

### Chain or common cause

The trail is:

* active when the middle node is not observed;
* blocked when the middle node is observed.

### Collider

The trail is:

* blocked when the collider and its descendants are unobserved;
* active when the collider or one of its descendants is observed.

## 9. D-Separation Algorithm

To test:

<img width="192" height="50" alt="image" src="https://github.com/user-attachments/assets/a94f7a05-bb79-4194-9fbb-42841518047a" />


use:

1. Find all paths between (X_i) and (X_j).
2. Divide each path into triplets.
3. Determine whether every triplet is active or inactive.
4. A path is blocked if at least one triplet is inactive.
5. If every path is blocked, the nodes are D-separated.

## 10. Network Topology and Independence

The structure of the network determines which independence assumptions are guaranteed.

* More edges usually create a more realistic but complex model.
* Fewer edges create more independence assumptions and simpler inference.
* Too much simplification may make the model inaccurate.

> **More realistic = more complex.**
> **More independence = simpler model.**

## 11. Variable Pruning

D-Separation can identify variables that are irrelevant to a query.

For an unconditional marginal (P(X)), only (X) and its ancestors are required.

Usually unnecessary:

* children;
* descendants;
* siblings;
* unrelated branches.

With evidence, variables separated from the query by blocked paths can also be removed.

## 12. Why Pruning Matters

Removing irrelevant variables:

* reduces the number of probability tables used;
* reduces summations and multiplications;
* saves memory;
* makes inference faster.

For example, in:

<img width="201" height="50" alt="image" src="https://github.com/user-attachments/assets/ffd7c525-5372-4a16-a872-32447a54906c" />


when calculating:


<img width="175" height="50" alt="image" src="https://github.com/user-attachments/assets/9240b43d-46a5-459c-8c21-917c05d38618" />



variables (A) and (B) are irrelevant because observing (C) blocks the path to them.

## Key Points to Memorize

* **D-Separation:** tests conditional independence graphically.
* **All paths blocked:** variables are independent given the evidence.
* **One active path:** independence is not guaranteed.
* **Chain:** observing the middle node blocks the path.
* **Common cause:** observing the cause blocks the path.
* **Collider:** normally blocked.
* **Observed collider:** opens the path.
* **Observed collider descendant:** also opens the path.
* **Pruning:** remove variables separated from the query.
* **Main benefit:** simpler and faster inference.



















  ---















# 6. Variable Elimination

[Index](#Index)

## 1. Problem with Inference by Enumeration

Inference by enumeration calculates probabilities by:

1. selecting entries that match the evidence;
2. summing out hidden variables;
3. normalizing the result.

The problem is that it may generate a very large number of joint probability entries before summing them out.

With (n) binary hidden variables, it may require processing approximately:

<img width="74" height="49" alt="image" src="https://github.com/user-attachments/assets/c39f965f-7e71-4eb0-8b57-cc342fa0c0c1" />

combinations. 

## 2. Inference Using a Bayesian Network

A Bayesian Network stores smaller conditional probability distributions instead of the full joint distribution.

The joint probability is factorized as:

<img width="445" height="67" alt="image" src="https://github.com/user-attachments/assets/a8b448cb-5f3b-430a-a411-4437ebc26265" />


A specific joint probability entry can therefore be calculated by multiplying the corresponding entries from the node tables.

## 3. Enumeration Is Still Inefficient

Even without storing the complete joint distribution, enumeration still:

* generates many joint entries;
* repeats the same calculations;
* sums out variables only after expanding the expression.

> **Enumeration expands first and compresses later.**

Variable elimination avoids part of this repeated work.

## 4. Variable Elimination

**Variable Elimination** is an exact inference method that eliminates hidden variables as early as possible.

Instead of generating the complete expression, it:

* combines only the necessary tables;
* sums out one hidden variable at a time;
* stores smaller intermediate results.

> **Variable elimination compresses as soon as possible.**

## 5. Factors

A **factor** is a table that assigns values to combinations of variables.

Examples of factors include:

<img width="134" height="158" alt="image" src="https://github.com/user-attachments/assets/fef00453-102b-4341-9102-9133e43dfd5d" />


However, an intermediate factor does not always represent a normalized probability distribution. It may simply contain values used during computation.

## 6. Selecting Evidence

When evidence is observed, only the rows consistent with that evidence are kept.

<img width="574" height="135" alt="image" src="https://github.com/user-attachments/assets/065875f2-b5ae-4598-b9df-4276c7cb6edc" />


This reduces the number of rows and variables in the factor.

## 7. Product of Factors

The product of factors is also called a **join**.

<img width="523" height="393" alt="image" src="https://github.com/user-attachments/assets/b2dc2868-a558-495d-a60e-237f3b17d90a" />

The factors are multiplied using their shared variables.

## 8. Summing Out

To eliminate a variable, sum over all its possible values.

<img width="540" height="235" alt="image" src="https://github.com/user-attachments/assets/d14589ae-ca2a-4d25-9b43-e42a25d89464" />


This operation is also called:

* marginalization;
* sum-out;
* elimination.

It reduces the number of columns and rows in the factor.

## 9. Variable Elimination Algorithm

To calculate a conditional query such as:

<img width="165" height="64" alt="image" src="https://github.com/user-attachments/assets/ff34ce85-ca1f-4f02-a9e9-a943cd1b739b" />


use:

1. Prune irrelevant nodes and factors.
2. Restrict the factors using the evidence.
3. Choose a hidden variable.
4. Join all factors containing that variable.
5. Sum out the hidden variable.
6. Store the resulting factor.
7. Repeat until all hidden variables are eliminated.
8. Join the remaining factors.
9. Normalize.

> **Select, join, sum out, repeat, normalize.**

## 10. Example Structure

<img width="556" height="495" alt="image" src="https://github.com/user-attachments/assets/7dd7f26e-19a5-46e9-8b43-86045ed06958" />


## 11. Normalization

<img width="621" height="404" alt="image" src="https://github.com/user-attachments/assets/fc8292cd-8bbf-4da3-995f-74ea4d109605" />


## 12. Elimination Order

The order in which hidden variables are eliminated affects the size of intermediate factors.

A poor order may create very large factors.

A good order keeps intermediate factors as small as possible.

> **Same final result, different computational cost.**

## 13. Choosing the Best Order

For (n) hidden variables, there are:

<img width="81" height="57" alt="image" src="https://github.com/user-attachments/assets/4fe097b4-8fa6-48e2-884f-e5e13153ea8e" />


possible elimination orders.

Finding the optimal order is **NP-hard**, so heuristics are used.

### Min-Degree

Eliminate the variable with the fewest neighbours.

### Min-Fill

Eliminate the variable that introduces the fewest new connections between its neighbours.

### Max-Cardinality Search

Choose the variable with the largest number of connections to already visited variables.

Min-fill often produces smaller intermediate factors but requires more analysis.

## 14. Pruning

Before inference, irrelevant nodes can be removed.

A simple rule is:

> Remove leaf nodes that are neither query variables nor evidence variables.

Pruning reduces:

* the number of factors;
* the number of operations;
* memory usage.

## Key Points to Memorize

* **Enumeration:** expands many joint entries before summing.
* **Variable elimination:** eliminates hidden variables early.
* **Factor:** table of values over variables.
* **Selection:** keep rows matching evidence.
* **Join:** multiply factors.
* **Sum-out:** eliminate a variable by summing its values.
* **Algorithm:** select, join, sum out, repeat, normalize.
* **Elimination order matters:** it controls intermediate factor size.
* **Optimal order:** NP-hard to find.
* **Min-degree:** fewest neighbours.
* **Min-fill:** fewest new edges.
* **Pruning:** remove irrelevant variables.
* **Main benefit:** exact inference with fewer repeated calculations.



  





















---










# 7. Approximate Inference and Sampling

[Index](#index)

## 1. Why Approximate Inference Is Needed

Exact inference methods, such as enumeration and variable elimination, can become computationally expensive for large Bayesian Networks.

**Approximate inference** estimates probabilities using generated samples instead of calculating the exact result.

> **More samples = better approximation, but more computation.** 

## 2. Sampling in Bayesian Networks

Samples are generated by traversing the Bayesian Network in **topological order**, from parents to children.

For each variable:

1. use the values already sampled for its parents;
2. consult its Conditional Probability Table;
3. randomly select a value according to those probabilities.

A complete assignment of values to all variables represents one sample.

## 3. Estimating Probabilities

A probability can be estimated by counting the frequency of an event in the samples.

<img width="631" height="260" alt="image" src="https://github.com/user-attachments/assets/e6830231-9ccc-428a-a8cf-9c8a497ff3d9" />


The estimate approaches the true probability as the number of representative samples increases.

## 4. Prior Sampling

**Prior sampling** generates complete samples directly from the Bayesian Network.

Procedure:

1. order variables from parents to children;
2. sample root nodes;
3. sample each remaining node using its parents;
4. repeat (N) times.

### Advantage

Simple and useful for probabilities without evidence.

### Limitation

For conditional queries, many samples may not match the evidence.

> **Prior sampling = generate normally, then count.**

## 5. Rejection Sampling

**Rejection sampling** generates samples normally but keeps only those consistent with the evidence.

Procedure:

1. generate a complete sample;
2. compare it with the evidence;
3. keep it if it matches;
4. reject it otherwise;
5. continue until enough valid samples are collected.

### Advantage

Simple and produces valid posterior estimates.

### Limitation

If the evidence is unlikely, most samples are rejected.

The expected rejection rate is approximately:

<img width="205" height="60" alt="image" src="https://github.com/user-attachments/assets/ece5a69a-c209-4ebc-a6b9-f5411ed3d8df" />


> **Rejection sampling = generate, reject inconsistent samples, count.**

## 6. Likelihood Weighting

**Likelihood weighting** fixes evidence variables to their observed values, so no samples are rejected.

Procedure:

1. fix the evidence nodes;
2. sample the non-evidence nodes in topological order;
3. assign each sample a weight;
4. accumulate weights for each query value;
5. normalize.

The sample weight is:

<img width="362" height="76" alt="image" src="https://github.com/user-attachments/assets/af000322-063a-4758-9663-ce56d4e9a380" />


## 7. Using the Weights

For each query value, add the weights of the corresponding samples.

<img width="554" height="334" alt="image" src="https://github.com/user-attachments/assets/48a3f8be-a1a4-401e-8b3c-005ce7009094" />


### Advantage

Every generated sample is used.

### Limitation

Evidence on downstream nodes may produce many samples with extremely low weights.

> **Likelihood weighting = fix evidence, weight samples, normalize.**

## 8. Gibbs Sampling

**Gibbs sampling** is a Markov Chain Monte Carlo method.

Instead of generating independent complete samples, it repeatedly changes one non-evidence variable at a time.

Procedure:

1. fix the evidence variables;
2. randomly initialize all other variables;
3. choose one non-evidence variable;
4. resample it conditioned on the current values of the others;
5. repeat;
6. estimate probabilities from the generated states.

> **Gibbs sampling = fix evidence and repeatedly resample hidden variables.**

## 9. Markov Blanket

When resampling a variable (X), Gibbs sampling does not need every variable in the network.

It only needs the **Markov blanket** of (X):

* parents of (X);
* children of (X);
* other parents of (X)'s children.

Given its Markov blanket, (X) is conditionally independent of the rest of the network.

## 10. Gibbs Sampling Limitations

### Convergence

The Markov chain may take time to reach the correct distribution.

### Burn-in period

The first samples are often discarded because the chain has not yet converged.

### Correlated samples

Successive samples are dependent because each sample is based on the previous state.

### Thinning

To reduce correlation, keep only every (k)-th sample.

## 11. Comparison of the Methods

| Method               | Main idea                                | Main limitation                         |
| -------------------- | ---------------------------------------- | --------------------------------------- |
| Prior sampling       | Generate samples normally                | Poor for queries with evidence          |
| Rejection sampling   | Discard samples that contradict evidence | Inefficient for unlikely evidence       |
| Likelihood weighting | Fix evidence and weight samples          | High weight variance                    |
| Gibbs sampling       | Repeatedly resample hidden variables     | Slow convergence and correlated samples |

## 12. When to Use Each Method

* **Prior sampling:** queries without evidence.
* **Rejection sampling:** evidence has a reasonably high probability.
* **Likelihood weighting:** evidence is likely or near the root nodes.
* **Gibbs sampling:** large and complex networks with different evidence patterns.

## Key Points to Memorize

* **Approximate inference:** estimates probabilities using samples.
* **More samples:** usually improve accuracy.
* **Prior sampling:** samples directly from the network.
* **Rejection sampling:** keeps only evidence-consistent samples.
* **Likelihood weighting:** fixes evidence and assigns weights.
* **Gibbs sampling:** resamples one hidden variable at a time.
* **Markov blanket:** parents, children, and children’s other parents.
* **Burn-in:** discard early Gibbs samples.
* **Thinning:** keep every (k)-th sample.
* **Main trade-off:** faster computation in exchange for approximate results.
























---

















# 8. Markov Chains

[Index](#index)

## 1. What Is a Markov Chain?

A **Markov chain** models a system that changes between states over time using probabilities.

Examples include:

* weather changes;
* stock market states;
* patient recovery;
* text generation;
* web navigation.

It is the basis for more advanced models such as Hidden Markov Models and Markov Decision Processes. 

## 2. Markov Property

The **Markov property** states that the future depends only on a limited number of recent states.

For a first-order Markov chain:

<img width="402" height="67" alt="image" src="https://github.com/user-attachments/assets/a635d8c8-484f-4b54-b4fe-4f13a510787f" />


> **The future is independent of the past, given the present.**

### Order of a Markov chain

* **First order:** depends on the previous state.
* **Second order:** depends on the previous two states.
* **(n)-th order:** depends on the previous (n) states.

## 3. Initial Distribution

The initial distribution represents our belief about the system at time (0):

<img width="434" height="160" alt="image" src="https://github.com/user-attachments/assets/dc4f9322-c9e0-45ee-9c59-26b760584b3d" />


This means:

* probability of sun: (0.7);
* probability of rain: (0.3).

It is a starting belief, not necessarily the general prior probability of the variable.

## 4. Transition Model

The transition model gives the probability of moving from one state to another:

<img width="438" height="190" alt="image" src="https://github.com/user-attachments/assets/71313fb6-ec8c-49bc-a280-3b5f254d2f5d" />


Using the state order ([sun,rain]):

<img width="294" height="132" alt="image" src="https://github.com/user-attachments/assets/1434d890-708c-42dd-8627-524054c9feab" />


Each row must sum to (1).

## 5. State-Space Representation

A Markov chain can be represented as a graph:

* nodes represent states;
* arrows represent possible transitions;
* arrow values represent transition probabilities.

Unlike a traditional static Bayesian Network, a Markov chain grows dynamically across time:

<img width="282" height="68" alt="image" src="https://github.com/user-attachments/assets/369aac79-c839-4399-b471-5f1199e3ed28" />


## 6. Probability of a Specific Sequence

The probability of a complete sequence is:

<img width="402" height="85" alt="image" src="https://github.com/user-attachments/assets/d53d3075-6d87-49a1-97d1-1139ad68ee44" />


Example: probability of rain for three consecutive days:

<img width="644" height="65" alt="image" src="https://github.com/user-attachments/assets/b98f6273-dbd7-4c74-b0df-a6103fa90115" />


> **Sequence probability = initial probability × transitions.**

## 7. Conditional Sequence

When the initial state is already known:

<img width="406" height="92" alt="image" src="https://github.com/user-attachments/assets/b30a35e0-2274-48cc-8bff-83ea3353d7fc" />


<img width="624" height="145" alt="image" src="https://github.com/user-attachments/assets/a8d000f6-d091-4676-a65c-894cb6a071d5" />


## 8. Future State Distribution

To calculate the probability of a state at time (t), sum over every possible previous state:

<img width="613" height="89" alt="image" src="https://github.com/user-attachments/assets/1d820c73-8b21-48f4-90d0-f308337ffc17" />


This is a recursive calculation known as the **Mini-Forward Algorithm**.

> **Multiply transition probabilities, then sum over previous states.**

## 9. Matrix Calculation

<img width="418" height="454" alt="image" src="https://github.com/user-attachments/assets/89e9d170-7dcd-4922-bbd6-8aa1a3f383c4" />


This is more efficient than listing every possible sequence.

## 10. Multi-Step Transitions

The matrix:

<img width="72" height="60" alt="image" src="https://github.com/user-attachments/assets/e3686d39-dcaa-4efe-aef7-662f594347e6" />


contains the transition probabilities after (t) steps.

Each row represents the future distribution for a specific starting state.

<img width="543" height="227" alt="image" src="https://github.com/user-attachments/assets/67dd9597-423c-400c-8764-b79a58bcb332" />


## 11. Irreducibility and Aperiodicity

A chain is **irreducible** when every state can eventually be reached from every other state.

A chain is **aperiodic** when it does not follow a fixed repeating cycle.

For a finite Markov chain, irreducibility and aperiodicity allow the distribution to converge to one unique stationary distribution.

## 12. Stationary Distribution

<img width="636" height="275" alt="image" src="https://github.com/user-attachments/assets/8f0864c2-05ac-483e-a332-0fe9ee7f2ae0" />

This means that, in the long run:

* approximately (66.7%) of states are sunny;
* approximately (33.3%) are rainy.

Under the required conditions, the same result is reached regardless of the initial distribution.

## 13. Computing the Stationary Distribution

<img width="529" height="459" alt="image" src="https://github.com/user-attachments/assets/4791dd91-c80b-42df-9d1c-05b97a7746fc" />

### Eigenvectors

The stationary distribution is the normalized eigenvector of (T^\top) associated with eigenvalue (1).

### MCMC

Run the chain for a long time and estimate each probability using the proportion of visits to each state.

## 14. Applications

### PageRank

* states are web pages;
* transitions are hyperlinks;
* the stationary probability determines how frequently each page is visited.

### MCMC

Methods such as Gibbs sampling construct a Markov chain whose stationary distribution is the target probability distribution.

<img width="621" height="734" alt="image" src="https://github.com/user-attachments/assets/67fc4e84-e5e4-462a-97b8-57d08ff0a44e" />

























---

















# 9. Hidden Markov Models

[Index](#index)

## 1. What Is a Hidden Markov Model?

A **Hidden Markov Model (HMM)** represents a system that evolves over time but whose true states cannot be observed directly.

Instead, we observe **emissions** or **evidence** produced by those hidden states. The diagram on page 4 contrasts this with a normal Markov chain: Markov states are visible, while HMM states are hidden and only their emissions are observed. 

Example:

* hidden state: whether it is raining;
* observation: whether someone carries an umbrella.

> **Goal: infer hidden states from observable evidence.**

## 2. Structure of an HMM

<img width="548" height="591" alt="image" src="https://github.com/user-attachments/assets/8559d24a-a936-4abc-9a3a-12b999fadc4b" />



## 3. Markov Property

The current hidden state depends only on the previous hidden state:

<img width="365" height="48" alt="image" src="https://github.com/user-attachments/assets/716a2e7b-2ae7-4d90-b4e7-5c89f29628e5" />


> **Future state depends only on the present state.**

## 4. Emission Independence

The current observation depends only on the current hidden state:

<img width="365" height="48" alt="image" src="https://github.com/user-attachments/assets/69e1bc22-5f2a-485d-81f7-63756ae40865" />



Previous observations and states do not provide additional information once (X_t) is known.

## 5. Time Invariance

The same transition and emission probabilities are reused at every time step:

<img width="306" height="91" alt="image" src="https://github.com/user-attachments/assets/d5e5923b-0061-4ebb-872a-8c73f82e12e8" />


Therefore, even an infinite sequence can be represented with a fixed number of parameters.

## 6. Main HMM Inference Tasks

### Filtering

Estimates the current hidden state using all evidence observed so far:

<img width="143" height="54" alt="image" src="https://github.com/user-attachments/assets/2e511b48-ae11-4d16-8d69-96a9b5c9c1a1" />


Used in real-time applications such as tracking, speech recognition and sensor fusion.

### Prediction

Estimates a future state using current and past evidence:

<img width="143" height="54" alt="image" src="https://github.com/user-attachments/assets/1f4dfb77-2286-470c-86b8-f6b50a7256b7" />


It uses the transition model without new evidence.

### Smoothing

Estimates a past hidden state using both earlier and later evidence:

<img width="255" height="59" alt="image" src="https://github.com/user-attachments/assets/8aabbb2d-6174-41f1-8860-aa710a5d4a11" />


It is more accurate than filtering but requires the complete evidence sequence.

### Most Likely Explanation

Finds the most probable complete sequence of hidden states:

<img width="255" height="59" alt="image" src="https://github.com/user-attachments/assets/105399c9-2938-4aba-ad01-e4189fc5fa38" />


This is solved using the **Viterbi algorithm**.

## 7. Filtering and the Forward Algorithm

The **Forward Algorithm** recursively estimates the current hidden state.

It has two steps:

1. **Predict:** move the probability distribution forward in time.
2. **Update:** incorporate the new observation.

> **Forward Algorithm = predict, update, normalize.**

## 8. Predict Step

<img width="570" height="218" alt="image" src="https://github.com/user-attachments/assets/8303547c-f726-4048-a238-82e72ecf8091" />


This combines:

* the previous belief;
* the transition probabilities;
* every possible previous state.

## 9. Update Step

After observing (e_t), update the prediction using the emission model:

<img width="420" height="68" alt="image" src="https://github.com/user-attachments/assets/22501e17-50c5-4789-b6d2-50872f472174" />


where (\alpha) is a normalization constant.

The observation increases the probability of states that are more likely to produce that evidence.

## 10. Complete Forward Recursion

<img width="624" height="308" alt="image" src="https://github.com/user-attachments/assets/eb226694-d3eb-4193-a637-548ffb729286" />


## 11. Umbrella and Rain Example

<img width="595" height="609" alt="image" src="https://github.com/user-attachments/assets/fc15268e-91d2-4e0d-a4ef-56e356517ec0" />


## 12. Matrix Form

Let (T) be the transition matrix.

<img width="606" height="235" alt="image" src="https://github.com/user-attachments/assets/39aba86c-f017-43c7-b5c1-46ee7dd598a1" />


The resulting vector must be normalized so its values sum to (1).

## 13. Prediction

Prediction estimates future states after the latest evidence:

<img width="170" height="61" alt="image" src="https://github.com/user-attachments/assets/c1d1faa8-d467-4b3b-a424-7191c975ad19" />


Only the predict step is repeated because there are no future observations to use.

As (k) becomes large:

* uncertainty generally increases;
* the distribution may converge to the stationary distribution.

## 14. Smoothing

Smoothing combines:

* a **forward pass**, using evidence up to time (t);
* a **backward pass**, using evidence after time (t).

<img width="433" height="56" alt="image" src="https://github.com/user-attachments/assets/d41e4494-e68b-40b9-813f-3a9d71a5e7a5" />


> **Filtering uses past evidence; smoothing uses past and future evidence.**

## 15. Viterbi Algorithm

The **Viterbi algorithm** finds the single most likely sequence of hidden states.

Unlike filtering, it does not calculate only the most likely state at each individual time. It searches for the best overall path through the sequence.

Applications include:

* most likely word sequence;
* part-of-speech tagging;
* gene annotation;
* speech recognition.

## 16. Related Bayesian Filters

### HMM Forward Algorithm

* discrete states;
* maintains the complete state distribution.

### Kalman Filter

* continuous states;
* linear dynamics;
* Gaussian noise;
* maintains mean and covariance.

### Particle Filter

* nonlinear or non-Gaussian systems;
* approximates the distribution using weighted samples.

## Key Points to Memorize

<img width="612" height="442" alt="image" src="https://github.com/user-attachments/assets/cd391a7d-d2d3-494c-85e3-3c260f56011c" />
































---



















# 10. Classification and Naive Bayes

[Index](#index)

## 1. Classification

**Classification** assigns a class, category, or label to an object based on its features.

Examples:

* email → spam or ham;
* text → positive or negative;
* image → cat or dog;
* patient data → disease type;
* customer data → credit approved or rejected.

The model performing the classification is called a **classifier**. Classification can be:

* **binary:** two possible classes;
* **multiclass:** more than two classes. 

## 2. Features and Classes

A classifier receives a set of features:

<img width="481" height="308" alt="image" src="https://github.com/user-attachments/assets/ab712df9-5d80-4d4f-84c3-62aad0717eba" />


Other useful features may include the sender, subject line, sending time, or formatting style.

## 3. Combining Evidence

One feature alone may provide weak evidence.

For example, the word “free” can appear in both spam and legitimate emails.

A classifier combines the evidence from many features to produce a stronger prediction.

> **Several weak clues can create one strong classification.**

## 4. Naïve Bayes Structure

Naïve Bayes can be represented as a simple Bayesian Network:

<img width="132" height="158" alt="image" src="https://github.com/user-attachments/assets/d112406c-0776-4d7f-8e51-ef2b09fa0ff3" />


The class is the parent of every feature. The network diagram on page 18 uses this structure for spam detection, with the spam/ham class connected to every word feature.

## 5. Naïve Independence Assumption

Naïve Bayes assumes that all features are **conditionally independent given the class**:

<img width="540" height="295" alt="image" src="https://github.com/user-attachments/assets/19f4b5e1-29e2-4f93-a11f-01b53b7be5e3" />


This assumption is often unrealistic because words can depend on one another.

It is called **Naïve Bayes** because it makes this simplifying assumption.

## 6. Bag-of-Words

In text classification, Naïve Bayes often uses a **bag-of-words** representation.

This treats words as independent items and usually ignores:

* word order;
* grammar;
* sentence structure.

More complex approaches may use:

* bigrams: sequences of two words;
* trigrams: sequences of three words.

## 7. Classification Formula

<img width="576" height="337" alt="image" src="https://github.com/user-attachments/assets/2c89f3ac-c2b6-47a5-91e3-53cb2c58d0a6" />


## 8. Classification Procedure

<img width="579" height="468" alt="image" src="https://github.com/user-attachments/assets/4fa9dc6b-9d20-4854-918f-2477bb7e8d12" />


## 9. Observed and Unobserved Features

When calculating:

<img width="172" height="43" alt="image" src="https://github.com/user-attachments/assets/e289753b-d021-4fc3-9dce-2a150408321b" />


unobserved leaf variables can usually be removed from the calculation.

In practice, the classifier mainly multiplies the probabilities of the features that were actually observed.

## 10. Numerical Underflow

Multiplying many small probabilities may produce a number too small for the computer to represent accurately.

This is called **numerical underflow**.

<img width="498" height="262" alt="image" src="https://github.com/user-attachments/assets/07a77c93-bb72-4489-a0f8-440c1ceede01" />


Logarithms convert multiplication into addition.

> **Products of probabilities become sums of log probabilities.**

## 11. Classification with Log Scores

The predicted class can be found directly using:

<img width="399" height="88" alt="image" src="https://github.com/user-attachments/assets/3b586036-8a40-4ee3-9238-dc5b5b9858f0" />


When only the class label is required, calculating normalized posterior probabilities is unnecessary.

The class with the largest log score is also the class with the largest original probability.

## 12. Recovering Posterior Probabilities

To obtain the complete posterior distribution, exponentiate and normalize the log scores.

First subtract the largest log score for numerical stability:

<img width="527" height="213" alt="image" src="https://github.com/user-attachments/assets/ffc49542-c848-4f75-8ec9-6850172f85e5" />


## 13. Spam Classification Example

The PDF compares two emails:

* “Hi António, how do you do?” is classified mostly as **ham**;
* “Do you want to make some money?” is classified more strongly as **spam**.

Words such as “money”, “make”, “some”, and “want” collectively provide stronger spam evidence, even though individual words may not be decisive.

## 14. Learning the Probabilities

Naïve Bayes requires a **labeled training dataset**.

From the dataset, estimate:

### Class prior

<img width="527" height="205" alt="image" src="https://github.com/user-attachments/assets/67a3a408-9f7b-4741-8559-816802a5289a" />


These probabilities are estimated by counting how frequently features occur within each class.

## 15. Zero-Probability Problem

A feature may not appear in the training examples of a particular class.

This can produce:

<img width="225" height="48" alt="image" src="https://github.com/user-attachments/assets/e0994b79-6de8-4dcf-9be0-4192d7919910" />


Since Naïve Bayes multiplies probabilities, one zero makes the entire class score zero.

A common solution is **Laplace smoothing**, which adds a small count to every possible feature.

<img width="600" height="646" alt="image" src="https://github.com/user-attachments/assets/ce278562-1a40-4c6f-b896-c650de7520d2" />





























---



















# 11. Machine Learning, Parameter Estimation and Evaluation

[Index](#index)

## 1. Learning from Data

The goal of machine learning is to estimate an unknown model parameter (\theta) from observed data (D).

Examples:

* probability that an email is spam;
* probability of a word given a class;
* parameters used by a classifier.

Bayes’ rule connects the data, parameter and prior knowledge:

<img width="569" height="181" alt="image" src="https://github.com/user-attachments/assets/666b19ba-0c33-49e9-9e27-831ce0dc64bb" />


---

## 2. Maximum Likelihood Estimation — MLE

<img width="626" height="513" alt="image" src="https://github.com/user-attachments/assets/5918acfd-4cea-4721-9723-03b37f214feb" />



---

## 3. Strengths and Weaknesses of MLE

### Strengths

* simple and intuitive;
* works well with large datasets;
* converges towards the true parameter as the amount of data increases.

### Weaknesses

* performs poorly with rare events;
* gives probability zero to unseen events;
* can overfit small datasets.

For example:

<img width="330" height="51" alt="image" src="https://github.com/user-attachments/assets/33386946-d3d0-47b9-b7a4-91bfde728a56" />


In Naïve Bayes, probabilities are multiplied. Therefore, one zero probability makes the entire class score zero.

---

## 4. Maximum A Posteriori — MAP

<img width="627" height="213" alt="image" src="https://github.com/user-attachments/assets/0d098f43-836a-445d-b551-c1664de3a342" />


MAP introduces a preference towards parameters considered more plausible before observing the data.

> **MLE = data only**
> **MAP = data + prior knowledge**

MAP is especially useful when the dataset is small or when prior knowledge is valuable.

---

## 5. Relationship Between MLE and MAP

<img width="581" height="267" alt="image" src="https://github.com/user-attachments/assets/910778b2-bade-4dc9-8cfd-24da6661041d" />


---

## 6. Zero-Probability Problem

Suppose a word never appeared in the training examples of a class:

<img width="146" height="52" alt="image" src="https://github.com/user-attachments/assets/38a0aaeb-c954-4781-b506-0c0f7b870840" />


This does not mean the word is impossible in that class. It only means it was not observed in the available training data.

Without correction, one unseen word can incorrectly make the probability of an entire document equal to zero.

---

## 7. Laplace Smoothing

<img width="621" height="460" alt="image" src="https://github.com/user-attachments/assets/ec1a3e7c-93ca-4c2a-880f-4c6758de377c" />


---

## 8. Lidstone Smoothing

<img width="628" height="354" alt="image" src="https://github.com/user-attachments/assets/0d99cdcc-9317-442f-a0c2-dfc61b4b8a6a" />


---

## 9. Why It Is Called Smoothing

<img width="673" height="404" alt="image" src="https://github.com/user-attachments/assets/07b9ea55-2dfd-4658-a198-f0960725e8e0" />


---

## 10. Bayesian Interpretation of Smoothing

Add-(\alpha) smoothing corresponds to using a **symmetric Dirichlet prior** over the probability distribution.

It acts as though every word had already been observed (\alpha) times.

The parameter (\alpha) represents the strength of the belief that the true distribution is close to uniform.

The table on pages 22–23 connects the concepts:

* Bayes’ rule combines likelihood and prior;
* MLE uses data only;
* MAP uses data and prior;
* smoothing introduces pseudo-counts and regularization.

A technical distinction from the PDF is that add-(\alpha) smoothing is the **Bayesian posterior mean** under a symmetric Dirichlet prior; it coincides with the usual MAP form only in particular parameterizations, including the stated (\alpha=1) case.

---

## 11. Overfitting

**Overfitting** occurs when a model learns peculiarities and noise in the training data instead of general patterns.

Typical evidence:

* high training performance;
* considerably lower test performance.

This is called a large **train–test performance gap**.

Ways to reduce overfitting include:

* smoothing;
* regularization;
* more training data;
* feature selection;
* simpler models.

---

## 12. Smoothing vs. Regularization

<img width="673" height="404" alt="image" src="https://github.com/user-attachments/assets/9ab42093-beac-4b18-8912-5211e7be1c42" />


---

## 13. Accuracy

Accuracy is the proportion of predictions that are correct:

<img width="331" height="78" alt="image" src="https://github.com/user-attachments/assets/fd2ddbe0-30eb-41b2-8e0c-d07d4d9a1b50" />


Accuracy is useful but may be misleading for imbalanced datasets.

For example, if (90%) of emails are ham, a classifier that always predicts ham obtains (90%) accuracy but detects no spam.

---

## 14. Confusion Matrix

For binary classification, predictions can be divided into:

* **True Positive — TP:** correctly predicted positive;
* **False Positive — FP:** incorrectly predicted positive;
* **False Negative — FN:** incorrectly predicted negative;
* **True Negative — TN:** correctly predicted negative.

These values are used to calculate more informative metrics.

---

## 15. Precision, Recall and F1

### Precision

Measures how many positive predictions were correct:

<img width="331" height="78" alt="image" src="https://github.com/user-attachments/assets/9b4b5467-d605-4e2a-a815-7f211582db0c" />


High precision means few false positives.

### Recall

Measures how many actual positive examples were detected:

<img width="331" height="78" alt="image" src="https://github.com/user-attachments/assets/25b97cfc-ceda-450a-8c86-e611a21d775d" />


High recall means few false negatives.

### F1-score

Balances precision and recall:

<img width="331" height="78" alt="image" src="https://github.com/user-attachments/assets/3efb6c56-4af8-46bd-8fc0-12d9199ce530" />


> **Precision:** Are positive predictions correct?
> **Recall:** Were the actual positives found?
> **F1:** Balance between precision and recall.

---

## 16. Training, Validation and Test Sets

The model should not be evaluated using the same data used for training.

The dataset is normally divided into:

* **training set:** learns model parameters;
* **validation set:** selects hyperparameters such as (\alpha);
* **test set:** evaluates the final model.

<img width="474" height="168" alt="image" src="https://github.com/user-attachments/assets/902945ca-5f16-4682-ab36-79038b63c1f5" />


For very small datasets, **cross-validation** can provide a more reliable evaluation.

---

## 17. Stratified Sampling

When splitting an imbalanced dataset, each subset should preserve approximately the same class proportions.

Example:

* original data: (90%) ham and (10%) spam;
* training, validation and test sets should maintain similar proportions.

**Stratified sampling** ensures that the class distribution is preserved.

This reduces bias and prevents the minority class from being absent from a subset.

---

## 18. Text Preprocessing

### Tokenization

Divides text into smaller elements such as words or characters.

Example:

```text
"They lived happily."
```

becomes:

```text
["They", "lived", "happily", "."]
```

### Stemming

Reduces words using rule-based truncation. The result may not be a valid word.

```text
happily → happi
```

### Lemmatization

Reduces words to valid dictionary forms using linguistic knowledge.

```text
happily → happy
```

---

## 19. Practical Libraries

### Pandas

Used for:

* data cleaning;
* filtering;
* transformation;
* handling structured data with DataFrames.

### Scikit-learn

Provides tools for:

* machine learning models;
* dataset splitting;
* preprocessing;
* training and evaluation.

### NLTK

Used for natural language processing tasks such as:

* tokenization;
* stemming;
* lemmatization;
* part-of-speech tagging.

---

## 20. Naïve Bayes Implementations

The comparison table on pages 33–34 distinguishes three common Scikit-learn implementations.

### MultinomialNB

Used for count or frequency data.

Typical applications:

* spam detection;
* document classification;
* news categorization.

Features may repeat within one sample, such as a word appearing several times.

<img width="438" height="82" alt="image" src="https://github.com/user-attachments/assets/7949a264-7655-4840-9290-e04aeaec7061" />


### CategoricalNB

Used for categorical attributes where each feature has one category per sample.

Examples:

* colour of a fruit;
* discrete symptoms;
* age-group categories.

<img width="438" height="82" alt="image" src="https://github.com/user-attachments/assets/0585e5c2-6903-4ea9-a57f-03b42706f244" />


### GaussianNB

Used for continuous numerical features assumed to follow Gaussian distributions.

Examples:

* blood sugar values;
* flower measurements;
* continuous sensor readings.

---

# Key Points to Memorize

<img width="576" height="721" alt="image" src="https://github.com/user-attachments/assets/7d108f59-95fd-4cfa-a05c-25a7a32ec87f" />






























---

























# 12. Pandas Crash Course

[Index](#index)


## 1. What Is Pandas?

**Pandas** is a Python library used to load, manipulate, clean and analyse structured data.

It is built on top of NumPy and is commonly used for:

* numerical tables;
* datasets;
* time series;
* data preprocessing;
* machine learning preparation.

Import it using:

```python
import pandas as pd
```



---

## 2. DataFrames and Series

A **DataFrame** is a two-dimensional table, similar to an Excel spreadsheet.

* **Rows:** observations or records.
* **Columns:** variables or features.
* **Index:** labels identifying rows.
* **Series:** one individual column.

The index is normally displayed on the left but is not necessarily part of the dataset itself.

---

## 3. Loading Data

Pandas can load several file formats:

```python
df = pd.read_csv("filename.csv")
df = pd.read_csv("filename.zip")
df = pd.read_excel("filename.xlsx")
df = pd.read_json("filename.json")
```

These functions normally return a DataFrame.

---

## 4. Inspecting a DataFrame

Useful commands include:

```python
df.head()
```

Shows the first five rows.

```python
df.tail()
```

Shows the last five rows.

```python
df.shape
```

Returns:

```text
(number of rows, number of columns)
```

Other useful methods:

```python
df.columns
df.info()
df.describe()
df.corr(numeric_only=True)
```

* `columns`: column names.
* `info()`: data types and missing values.
* `describe()`: statistics such as mean and quartiles.
* `corr()`: correlations between numerical columns.

---

## 5. Selecting Columns

Select one column:

```python
column = df["column_name"]
```

or:

```python
column = df.column_name
```

This normally returns a **Series**.

Select several columns:

```python
columns = df[["column1", "column2"]]
```

This returns a DataFrame.

Bracket notation is safer because it also works with column names containing spaces or special characters.

---

## 6. Selecting Rows with Slicing

Examples:

```python
df[0:5]
```

First five rows.

```python
df[-5:]
```

Last five rows.

```python
df[0:5:2]
```

First five rows, taking every second row.

```python
df[::-1]
```

All rows in reverse order.

With this syntax, a slice using `:` is required.

---

## 7. Selecting with `iloc` and `loc`

### `iloc`

Uses numerical positions:

```python
df.iloc[0]
df.iloc[0:5]
df.iloc[-1]
df.iloc[0:5, 0:2]
df.iloc[0:5, [0, 2]]
```

General form:

```python
df.iloc[row_positions, column_positions]
```

### `loc`

Uses index labels and column names:

```python
df.loc[0:4, ["column1", "column2"]]
```

> **`iloc` = positions**
> **`loc` = labels**

---

## 8. Detecting Missing Values

Check missing values:

```python
df.isnull()
```

Count missing values in each column:

```python
df.isnull().sum()
```

Check whether each column contains missing values:

```python
df.isnull().any()
```

Check which rows contain at least one missing value:

```python
df.isnull().any(axis=1)
```

### Meaning of `axis`

* `axis=0`: perform the operation down the rows, producing a result per column.
* `axis=1`: perform the operation across columns, producing a result per row.

---

## 9. Handling Missing Values

Remove rows containing missing values:

```python
df = df.dropna()
```

Remove columns containing missing values:

```python
df = df.dropna(axis=1)
```

Replace missing values with zero:

```python
df = df.fillna(0)
```

Replace missing numerical values with column means:

```python
df = df.fillna(df.mean(numeric_only=True))
```

The best method depends on why the values are missing and how much data would be lost.

---

## 10. Other Preprocessing Operations

Remove duplicate rows:

```python
df = df.drop_duplicates()
```

Remove columns:

```python
df = df.drop(columns=["column1", "column2"])
```

Remove a row by index:

```python
df = df.drop(6)
```

Replace values in one column:

```python
df["column"] = df["column"].replace("old", "new")
```

Map values to new values:

```python
df["column"] = df["column"].map({
    "old1": "new1",
    "old2": "new2"
})
```

`map()` is useful for encoding categories:

```python
df["Class"] = df["Class"].map({
    "spam": 1,
    "ham": 0
})
```

---

## 11. Converting to NumPy

Convert the complete DataFrame to a NumPy array:

```python
array = df.values
```

A more explicit modern form is:

```python
array = df.to_numpy()
```

Convert one column:

```python
array = df["column"].to_numpy()
```

Convert one row:

```python
array = df.iloc[0].to_numpy()
```

NumPy arrays are often more efficient and may be required by machine learning libraries.

Column names and the index are not included in the resulting array.

---

## 12. Grouping and Aggregation

Group rows according to a column:

```python
df.groupby("column")
```

Common aggregation operations:

```python
df.groupby("column").mean()
df.groupby("column").sum()
df.groupby("column").count()
df.groupby("column").size()
```

Example: calculate average height by gender:

```python
df.groupby("Gender")["Height"].mean()
```

This performs three operations:

1. Split rows by gender.
2. Select the height column.
3. Calculate the mean for each group.

---

## 13. Counting Values

Count how many times each value appears:

```python
df["column"].value_counts()
```

Count distinct values:

```python
df["column"].nunique()
```

Return the distinct values:

```python
df["column"].unique()
```

---

## 14. Dates and Numerical Conversion

Convert strings into dates:

```python
df["Date"] = pd.to_datetime(df["Date"])
```

Specify the format:

```python
df["Date"] = pd.to_datetime(
    df["Date"],
    format="%Y-%m-%d"
)
```

For dates beginning with the day:

```python
df["Date"] = pd.to_datetime(
    df["Date"],
    dayfirst=True
)
```

Convert a column to numbers:

```python
df["column"] = pd.to_numeric(
    df["column"],
    errors="coerce"
)
```

Using `errors="coerce"` changes invalid values into missing values.

---

## 15. Sampling and Shuffling

Shuffle all rows:

```python
df = df.sample(frac=1)
```

Randomly select 20% of the rows:

```python
sample = df.sample(frac=0.2)
```

Randomly select ten rows:

```python
sample = df.sample(n=10)
```

After shuffling, the index can be reset:

```python
df = df.sample(frac=1).reset_index(drop=True)
```

---

## 16. Renaming Columns

Rename one or more columns:

```python
df = df.rename(
    columns={
        "old_name": "new_name"
    }
)
```

This changes the column label without changing its data.

---

## 17. Copies and `inplace`

Many Pandas methods return a modified copy instead of changing the original DataFrame.

Assignment approach:

```python
df = df.dropna()
```

Direct modification:

```python
df.dropna(inplace=True)
```

To preserve the original DataFrame:

```python
df2 = df.copy()
df2.dropna(inplace=True)
```

Using `.copy()` is useful when creating a separate dataset for preprocessing.

---

# Key Points to Memorize

* **Pandas:** library for data manipulation and analysis.
* **DataFrame:** two-dimensional table.
* **Series:** one column.
* **Load CSV:**

```python
pd.read_csv("file.csv")
```

* **Inspect data:**

```python
head(), shape, info(), describe()
```

* **Select column:**

```python
df["column"]
```

* **`iloc`:** select using numerical positions.
* **`loc`:** select using labels.
* **Missing-value count:**

```python
df.isnull().sum()
```

* **Remove missing rows:**

```python
df.dropna()
```

* **Replace missing values:**

```python
df.fillna(...)
```

* **Remove duplicates:**

```python
df.drop_duplicates()
```

* **Group data:**

```python
df.groupby("column")
```

* **Count categories:**

```python
df["column"].value_counts()
```

* **Convert dates:**

```python
pd.to_datetime(...)
```

* **Convert to NumPy:**

```python
df.to_numpy()
```

* **Preserve original data:**

```python
df2 = df.copy()
```






































---





























# 13. Decision Trees and Random Forests

[Index](#index)

## 1. What Is a Decision Tree?

A **Decision Tree** is a machine learning model used for:

* classification;
* regression.

It predicts an output by repeatedly applying rules to the input features.

Decision Trees are:

* easy to understand;
* easy to explain;
* non-parametric, meaning they do not assume a specific data distribution;
* able to model nonlinear relationships. 

---

## 2. Structure of a Decision Tree

A Decision Tree contains:

* **root node:** the first decision;
* **internal nodes:** tests involving features;
* **branches:** possible results of each test;
* **leaf nodes:** final predictions or classes.

Example:

```text
             DB
           /    \
        Low      High
       /           \
   another test    Sick
```

To classify a new example, start at the root and follow the branches until reaching a leaf.

---

## 3. How a Decision Tree Is Built

The general algorithm is:

1. Choose a feature to split the data.
2. Divide the data into subsets.
3. Repeat the process in each subset.
4. Stop when a stopping condition is reached.

This is called **recursive partitioning**.

> **Decision Tree learning = repeatedly divide the data into purer groups.**

---

## 4. Choosing the Best Feature

The best feature is the one that reduces uncertainty or impurity the most.

Common impurity measures include:

* entropy;
* Gini impurity;
* log-loss.

The PDF focuses mainly on **entropy** and **information gain**.

---

## 5. Entropy

<img width="562" height="464" alt="image" src="https://github.com/user-attachments/assets/9033ded9-df77-4ddc-bc9d-74d092b4c159" />


---

## 6. Information Gain

<img width="544" height="365" alt="image" src="https://github.com/user-attachments/assets/0afb6252-1e97-4d62-9c73-1c4bc2d2d2de" />


---

## 7. Weighted Entropy

<img width="661" height="254" alt="image" src="https://github.com/user-attachments/assets/caf92d4d-8edf-4f02-a27d-d1ab28bc93df" />


The weights are always calculated relative to the number of samples in the **parent node**, not the complete original dataset.

---

## 8. Example of Feature Selection

In the PDF example:

* splitting by **Gender** produces information gain (0);
* splitting by **TB** produces information gain of approximately (0.15);
* splitting by **DB** produces information gain of approximately (0.61).

Therefore, **DB** is the best root feature because it produces the greatest reduction in uncertainty.

> The feature with the highest information gain is selected.

---

## 9. Pure Nodes

A node is **pure** when all its examples belong to the same class.

For a pure node:

<img width="112" height="40" alt="image" src="https://github.com/user-attachments/assets/7291701f-b438-43a7-994d-3e2c96d833ec" />


A pure leaf does not require another split because its prediction is already certain.

However, trees are not always grown until every leaf is pure, because this can cause overfitting.

---

## 10. Numerical Features

<img width="485" height="175" alt="image" src="https://github.com/user-attachments/assets/ef3917f5-2c2b-4c01-b25c-650dd24e4526" />

Algorithms usually test:

* unique observed values;
* midpoints between consecutive sorted values.

The best threshold is the one that maximizes impurity reduction.

The mean may be considered as a possible threshold, but it is not necessarily the best one.

---

## 11. Binary vs. Multi-Way Splitting

### Binary split

Each node creates two branches:

```text
Age ≤ 30
 /       \
Yes       No
```

### Multi-way split

A node can create more than two branches:

```text
Colour
 /   |   \
Red Blue Green
```

Binary splitting is more common.

Multi-way splitting can be useful for categorical variables with several values, but the specific method depends on the algorithm.

Scikit-learn Decision Trees use **binary splitting**.

---

## 12. Reading a Scikit-Learn Tree

A node in a Scikit-learn Decision Tree may display:

```text
x[1] <= 1.65
entropy = 0.863
samples = 466
value = [133, 333]
```

Meaning:

* `x[1] <= 1.65`: split rule;
* `entropy`: impurity of the node;
* `samples`: number of training examples in the node;
* `value`: number of examples from each class.

For:

```text
value = [133, 333]
```

the node contains:

* 133 examples from class 0;
* 333 examples from class 1.

---

## 13. Stopping Criteria

A Decision Tree can stop growing based on criteria such as:

* maximum tree depth;
* minimum number of samples required to split a node;
* minimum number of samples in a leaf;
* maximum number of leaf nodes.

These criteria control model complexity.

> **More complex tree = greater risk of overfitting.**

---

## 14. Overfitting and Regularization

A very deep tree may memorize the training data, including noise and rare examples.

Symptoms of overfitting:

* very high training accuracy;
* significantly lower test accuracy;
* poor performance on unseen data.

Ways to reduce overfitting include:

* limiting tree depth;
* increasing the minimum samples per split;
* increasing the minimum samples per leaf;
* limiting the number of leaves;
* pruning the tree.

Stopping criteria therefore act as **regularization**.

---

## 15. Pruning

**Pruning** removes branches that provide little useful predictive information.

It can:

* simplify the tree;
* improve generalization;
* reduce overfitting;
* make the model easier to interpret.

### Pre-pruning

Stops the tree before it becomes too complex.

Examples:

* maximum depth;
* minimum samples per split.

### Post-pruning

First grows a larger tree and then removes unnecessary branches.

---

## 16. Decision Tree Algorithms

Common algorithms include:

* **ID3:** uses information gain;
* **C4.5:** successor to ID3;
* **C5.0:** successor to C4.5;
* **CART:** Classification and Regression Trees.

Scikit-learn uses an optimized version of **CART**.

CART normally creates binary splits and can be used for both classification and regression.

---

## 17. Categorical Features

The Decision Tree implementations discussed in the PDF require categorical features to be encoded numerically before using them in Scikit-learn.

However, numerical encoding may accidentally introduce an order.

Example:

```text
Unhappy = 0
Neutral = 1
Happy = 2
```

This is appropriate because satisfaction has a natural order.

But:

```text
Red = 0
Blue = 1
Green = 2
```

incorrectly suggests that the colours are ordered.

For unordered categories, methods such as **one-hot encoding** are usually more suitable.

> **Numbers imply order, so categorical encoding must be chosen carefully.**

---

## 18. Feature Scaling

Decision Trees do not normally require feature scaling.

For example, a tree can use:

* age between 0 and 100;
* salary in thousands;
* probability between 0 and 1.

The tree only compares values against thresholds, so standardization is generally unnecessary.

---

## 19. Strengths of Decision Trees

Decision Trees are:

* easy to interpret;
* easy to visualize;
* useful for classification and regression;
* capable of learning nonlinear decision boundaries;
* able to represent interactions between features;
* not dependent on feature scaling;
* non-parametric.

---

## 20. Weaknesses of Decision Trees

Decision Trees:

* can overfit;
* can become very complex;
* may be unstable, because small data changes can create a different tree;
* can become biased when some classes dominate;
* do not guarantee the globally optimal tree;
* may generalize poorly when grown without restrictions.

Finding the globally optimal tree is computationally difficult, so practical algorithms use greedy choices at each node.

---

# Ensemble Learning

## 21. What Is Ensemble Learning?

**Ensemble learning** combines multiple models trained to solve the same problem.

The individual models are often called **weak learners**.

Their predictions are combined to form a stronger final model.

For classification, combination commonly uses:

* majority voting;
* probability averaging.

For regression, it commonly uses the average prediction.

> **Several models together can perform better than one model alone.**

---

## 22. Why Ensembles Help

A single Decision Tree can be unstable and may overfit.

Using several different trees can:

* reduce variance;
* reduce sensitivity to training noise;
* improve accuracy;
* improve robustness;
* reduce overfitting.

Random Forests are an important example of ensemble learning.

---

# Random Forests

## 23. What Is a Random Forest?

A **Random Forest** is an ensemble made from many Decision Trees.

Each tree is trained using:

1. a random sample of the training examples;
2. a random subset of features.

The final classification prediction is normally the most frequent class predicted by the trees.

<img width="324" height="51" alt="image" src="https://github.com/user-attachments/assets/4d6f0a73-151b-4db1-8cd5-a6d61d7bf066" />


Each tree votes for one class.

---

## 24. Bootstrap Sampling

Each tree is trained on a dataset generated by sampling the training data **with replacement**.

This is called **bootstrap sampling**.

With replacement means:

* some examples may appear several times;
* some examples may not appear at all;
* the generated sample can have the same size as the original dataset.

This makes the trees different from one another.

---

## 25. Random Feature Selection

Random Forests also select only a random subset of features when considering a split.

This prevents every tree from repeatedly selecting the same strongest feature.

It increases diversity between the trees, which makes the final ensemble more robust.

> **Random data + random features = diverse trees.**

---

## 26. Random Forest Algorithm

To train a forest with (n) trees:

1. For each tree:

   * sample training examples with replacement;
   * select random feature subsets;
   * train a Decision Tree.
2. For a new example:

   * obtain a prediction from every tree;
   * choose the majority prediction.

For regression, average the tree predictions instead of taking the mode.

---

## 27. Number of Trees

Increasing the number of trees normally makes the Random Forest:

* more stable;
* more robust;
* less sensitive to overfitting.

However, it also increases:

* training time;
* prediction time;
* memory usage.

After a certain point, adding more trees may provide only small improvements.

---

## 28. Decision Tree vs. Random Forest

| Decision Tree       | Random Forest                 |
| ------------------- | ----------------------------- |
| One tree            | Many trees                    |
| Easy to interpret   | Harder to interpret           |
| Fast to train       | Slower to train               |
| Can overfit easily  | More resistant to overfitting |
| High variance       | Lower variance                |
| One prediction path | Combined predictions          |

A single tree is better when interpretability is the priority.

A Random Forest is usually better when predictive accuracy and robustness are more important.

---

# Key Points to Memorize

* **Decision Tree:** repeatedly divides data using feature-based rules.
* **Node:** feature test.
* **Branch:** result of the test.
* **Leaf:** final class or prediction.
* **Recursive partitioning:** repeatedly split each subset.
* **Entropy:** measures uncertainty.

<img width="565" height="172" alt="image" src="https://github.com/user-attachments/assets/d1a249ff-a3f0-4013-8b19-86c2defc6005" />

* **Best split:** highest information gain.
* **Numerical features:** split using thresholds.
* **Scikit-learn:** uses binary CART-style splits.
* **Deep trees:** greater overfitting risk.
* **Regularization:** limit depth, leaves or samples.
* **Pruning:** remove unnecessary branches.
* **No feature scaling is normally required.**
* **Ensemble learning:** combines several models.
* **Random Forest:** ensemble of Decision Trees.
* **Bootstrap:** sample data with replacement.
* **Random features:** create diversity between trees.
* **Final classification:** majority vote.
* **Main advantage of Random Forests:** greater accuracy and robustness than a single tree.




























---






















# 14. Resume of Resume

[Index](#index)




## Probabilistic Graphical Models

A **Probabilistic Graphical Model (PGM)** represents uncertain relationships between random variables using a graph.

<img width="575" height="308" alt="image" src="https://github.com/user-attachments/assets/65a316f7-8763-4892-af51-b101c8083a32" />


### Model simplification

A probabilistic model can be simplified by assuming that:

* Some variables are irrelevant.
* Some variables are independent.
* Some variables are conditionally independent given other variables.

Conditional independence means that knowing a variable (C) makes (A) and (B) independent:

<img width="323" height="66" alt="image" src="https://github.com/user-attachments/assets/7a865b33-1199-4ab8-915c-037d2cdf1b02" />


Simplification:

* Reduces complexity and storage.
* Makes calculations faster.
* Focuses on relevant variables.
* May introduce noise or reduce accuracy because the assumptions may not be completely true.

The objective is to find a balance between **simplicity and accuracy**. 




---





## D-Separation

**D-Separation** is a graphical rule used in Bayesian networks to determine whether two variables are **conditionally independent** given some observed variables.

A Bayesian network:

* Is a directed acyclic graph, or **DAG**.
* Has one random variable per node.
* Uses edges to represent direct dependencies.
* Conditions each variable only on its parents:

<img width="401" height="68" alt="image" src="https://github.com/user-attachments/assets/48b4cb06-5207-4b5b-882e-54310b7c6373" />


This is more efficient than the general chain rule, which may condition each variable on all previous variables.

### Main D-Separation rule

Two variables (X) and (Y) are conditionally independent given evidence (E) when **all paths between them are blocked**:

<img width="145" height="53" alt="image" src="https://github.com/user-attachments/assets/50f6cfb1-b2d2-4b5e-b176-1cf231d9b994" />


### Basic path structures

```text
Chain:          X → Z → Y
Common cause:   X ← Z → Y
Collider:       X → Z ← Y
```

* **Chain/common cause:** observing (Z) blocks the path.
* **Collider:** the path is normally blocked, but observing (Z), or one of its descendants, opens it.

D-Separation helps identify conditional independencies, reduce unnecessary calculations, simplify inference, and understand the dependency structure encoded by a Bayesian network. 






---





## Variable Elimination

**Variable Elimination (VE)** is an exact inference algorithm for Bayesian networks. It answers queries such as:

<img width="102" height="57" alt="image" src="https://github.com/user-attachments/assets/13de8e89-c261-42ce-a289-8a2e056f5566" />


by multiplying relevant **factors** and summing out hidden variables as early as possible, instead of constructing the full joint distribution.

```text
Select factors → multiply → sum out variable → repeat → normalize
```

A **factor** is a table of numerical values involving one or more variables.

### Elimination order

The order does not change the final exact answer, but it strongly affects:

* The size of intermediate factors.
* The number of new edges created between neighboring variables.
* The computation time and memory required.

Finding the optimal order is difficult, so heuristics are used:

* **Min-degree:** eliminate the variable with the fewest current neighbors.
* **Min-fill:** eliminate the variable that creates the fewest new edges between its neighbors.
* **Max-cardinality search:** orders variables according to how many connections they have to already selected variables.

These heuristics are efficient but may produce a suboptimal order. VE is generally more efficient than enumeration because it removes variables before intermediate tables become unnecessarily large. 







---









## Approximate Inference

**Approximate inference** estimates probabilities in large Bayesian networks by generating samples instead of computing the exact joint distribution.

It is useful when exact inference is too expensive. More samples usually mean **better precision**, but also more computation.

### Main methods

* **Prior sampling:** samples variables in topological order; does not directly handle evidence.
* **Rejection sampling:** generates samples and rejects those inconsistent with evidence; inefficient when evidence is rare.
* **Likelihood weighting:** fixes evidence variables and assigns a weight to each sample.
* **Gibbs sampling:** an **MCMC** method that repeatedly resamples non-evidence variables from conditional distributions.

Typical ranking in the questions:

```text
Gibbs → Likelihood weighting → Rejection → Prior sampling
```

**MCMC** generates a dependent sequence of samples using a Markov chain whose long-term distribution approximates the target distribution.

Approximate inference does **not guarantee exact answers**:

```text
More samples → higher accuracy → higher computational cost
```






---









## Markov Chains

A **Markov chain** models a system that changes between states over time.

It is defined by:

* An **initial distribution** (P(X_0))
* A **transition model** (P(X_t\mid X_{t-1}))

### First-order Markov property


<img width="356" height="57" alt="image" src="https://github.com/user-attachments/assets/d7268cde-e845-4e4c-a0a0-7ade839c262f" />


This means:

> Once the current state is known, older states provide no additional information for predicting the next state.

The future is **not completely independent**; it still depends on the current state. Transition probabilities also do not need to be equal.

Markov chains can be used to compute:

* Probability of a state sequence
* Probability distribution of a future state
* Long-term or stationary distribution

```text
Past → Current → Future
         ↑
Only the current state is needed to predict the next one
```















---










## ## Hidden Markov Models 

<img width="743" height="338" alt="image" src="https://github.com/user-attachments/assets/7f6e9216-ef16-4487-b7f6-4ce94249b4e8" />

## The four HMM inference tasks

| Task                    | What it asks                        | Evidence used           | Main algorithm    |
| ----------------------- | ----------------------------------- | ----------------------- | ----------------- |
| Filtering               | What is the current state?          | Past + current          | Forward algorithm |
| Prediction              | What will a future state be?        | Past + current          | Predict step      |
| Smoothing               | What was a past state?              | Past + current + future | Forward-backward  |
| Most likely explanation | What is the best complete sequence? | All available evidence  | Viterbi           |

<img width="656" height="284" alt="image" src="https://github.com/user-attachments/assets/0cfd557f-da87-4262-9bb5-40154f9fd2a5" />



A **Hidden Markov Model (HMM)** represents a sequence of **hidden states** that generate observable evidence:

```text
Hidden states:  X₀ → X₁ → X₂ → ...
                      ↓    ↓
Observations:         E₁   E₂
```

It is defined by:

<img width="388" height="55" alt="image" src="https://github.com/user-attachments/assets/48c31d44-c9ec-4e33-ae85-4e51151f5ed4" />


* **Initial distribution:** probability of each starting state.
* **Transition model:** the current state depends only on the previous state.
* **Emission model:** the current observation depends only on the current state.

Examples of emissions include audio signals, blood-test results and robot sensor readings. The real disease state, word class or robot position may be hidden.

The **Forward Algorithm** repeatedly predicts using transitions and updates using observations. **Viterbi** keeps the most probable path instead of summing all possible paths. 






















---

















## Decision Trees

A **Decision Tree** is a flowchart-like model used for **classification and regression**.

```text
Root → Internal decision nodes → Branches → Leaf outcome
```

* **Internal nodes:** tests or rules based on feature values.
* **Branches:** results of those tests.
* **Leaf nodes:** final class or predicted value.
* **Splitting:** divides data to create purer child nodes, commonly using information gain, entropy, or Gini impurity.

Decision trees are easy to interpret and do not require feature scaling. However, very deep trees may **overfit**. Limiting maximum depth or using **pruning** can improve generalization, although excessive restriction may cause underfitting.

**Random Forests** are ensembles of multiple decision trees trained with random data and feature subsets. Their predictions are combined by majority vote for classification or averaging for regression, reducing variance and improving robustness. 




---



## Addend


## 1. Probability distributions and basic inference

You still need a tiny section containing:

* **Joint:** (P(X,Y))
* **Conditional:** (P(X\mid Y))
* **Marginal:** (P(X))
* **Product rule:**

<img width="533" height="405" alt="image" src="https://github.com/user-attachments/assets/0aab21ee-8caa-4a81-bb9d-afdf720b21aa" />


* **Normalization:** divide every weight by the total so probabilities sum to (1).
* **Query variable:** what we want to calculate.
* **Evidence:** variables whose values are known.
* **Hidden variables:** unknown variables that must be summed out.

This is the foundation for enumeration, Bayesian networks, Variable Elimination and HMM calculations. 

## 2. Naïve Bayes

This is the largest model absent from your final summary.

Naïve Bayes is a classifier that assumes features are conditionally independent given the class:

<img width="340" height="52" alt="image" src="https://github.com/user-attachments/assets/0a4333c5-5ce4-418a-a3c7-b9015c616a77" />


Process:

```text
Calculate score for each class
→ normalize if probabilities are required
→ choose the class with the highest score
```

Example:

```text
Class: Spam / Ham
Features: words in the email
```

The assumption is “naïve” because words are not truly independent, but it makes computation much simpler. 

## 3. Learning, smoothing and evaluation

You need the difference between:

### MLE

Uses only the data:

<img width="340" height="52" alt="image" src="https://github.com/user-attachments/assets/b3e75ebf-7f2c-4497-abef-8de83927a380" />


### MAP

Uses data and prior knowledge:


<img width="340" height="52" alt="image" src="https://github.com/user-attachments/assets/f6d278bd-eb61-4048-9421-461d2ea8372a" />



```text
MLE = data only
MAP = data + prior
```

With a uniform prior, MAP becomes MLE.

You should also know the **zero-probability problem** and smoothing:

<img width="537" height="156" alt="image" src="https://github.com/user-attachments/assets/5cd01a3a-73e0-4c75-b5b9-e74ca9c5a35c" />



For evaluation, remember:

```text
Accuracy
Precision
Recall
F1-score
True/False Positives
True/False Negatives
Training vs test data
Overfitting vs generalization
```

These subjects are explicitly major parts of the learning chapter. 

## Smaller additions to your existing sections

<img width="704" height="380" alt="image" src="https://github.com/user-attachments/assets/3417e663-434d-4210-a516-e7649e0677c3" />

The decision-tree lecture treats information gain as the central rule for selecting a split. 

## Final assessment

Your current summaries are strong for quick multiple-choice revision, but the **really important missing blocks** are:

```text
1. Probability + inference by enumeration
2. Naïve Bayes
3. MLE, MAP, smoothing and evaluation
```

After adding those three, plus the few formulas above, the theoretical coverage becomes substantially complete for the uploaded course material.









