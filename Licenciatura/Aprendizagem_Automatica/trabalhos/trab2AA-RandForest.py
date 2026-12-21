#!/usr/bin/env python
# coding: utf-8

# In[27]:


import pandas as pd

# Caminho para os ficheiros
train_path = "classificacao-florestas/train.csv"
test_path = "classificacao-florestas/test.csv"
sample_submission_path = "classificacao-florestas/sample_submission.csv"

# Carregar os dados
train = pd.read_csv(train_path)
test = pd.read_csv(test_path)
sample_submission = pd.read_csv(sample_submission_path)

# Visualizar os primeiros dados
print(train.head())  # Mostra as primeiras linhas do conjunto de treino
print(test.head())   # Mostra as primeiras linhas do conjunto de teste
print(sample_submission.head())  # Mostra o formato do exemplo de submissão


# In[28]:


import seaborn as sns
import matplotlib.pyplot as plt

# Visualizar a distribuição das classes de floresta
sns.countplot(data=train, x='floresta')
plt.title('Distribuição das Classes de Floresta')
plt.show()


# In[29]:


X = train.drop(columns=['id', 'floresta'])  # Remove 'id' e 'Floresta'
y = train['floresta']  # Apenas a coluna 'Floresta'


# In[30]:


from sklearn.model_selection import train_test_split

X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)


# In[31]:


from sklearn.preprocessing import StandardScaler


scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_val = scaler.transform(X_val)
X_test = scaler.transform(test.drop(columns=['id']))


# In[32]:


from imblearn.over_sampling import SMOTE  # Para balanceamento de classes
smote = SMOTE(random_state=42)
X_train_res, y_train_res = smote.fit_resample(X_train, y_train)


# In[33]:


from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

# Criar o modelo
model = RandomForestClassifier(random_state=42)
model.fit(X_train_res, y_train_res)  # Treinar o modelo

# Avaliar o desempenho no conjunto de validação
y_pred = model.predict(X_val)
print("Accuracy na validação:", accuracy_score(y_val, y_pred))
print("\nRelatório de Classificação:\n", classification_report(y_val, y_pred))
print("\nMatriz de Confusão:\n", confusion_matrix(y_val, y_pred))


# In[34]:


test_predictions = model.predict(X_test)


# In[35]:


submission = pd.DataFrame({
    'id': test['id'],
    'Floresta': test_predictions
})

submission.to_csv('submission_RandForest.csv', index=False)


# In[ ]:




