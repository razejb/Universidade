#!/usr/bin/env python
# coding: utf-8

# In[6]:


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np


from sklearn.ensemble import ExtraTreesClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, StratifiedKFold, RandomizedSearchCV
from imblearn.over_sampling import SMOTE  # Para balanceamento de classes

# Configuração para reprodutibilidade
RANDOM_STATE = 42

# Caminho para os ficheiros
train_path = "classificacao-florestas/train.csv"
test_path = "classificacao-florestas/test.csv"
sample_submission_path = "classificacao-florestas/sample_submission.csv"

# Carregar os dados
train = pd.read_csv(train_path)
test = pd.read_csv(test_path)

# Visualizar a distribuição das classes de floresta
sns.countplot(data=train, x='floresta')
plt.title('Distribuição das Classes de Floresta')
plt.show()

# Dividir features e rótulos
X = train.drop(columns=['id', 'floresta'])  # Remove 'id' e 'floresta'
y = train['floresta']  # Apenas a coluna 'floresta'

# Ajustar os rótulos (se necessário)
y = y - y.min()

# Dividir os dados em treino e validação
X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=RANDOM_STATE, stratify=y)

# Normalizar os dados
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_val = scaler.transform(X_val)
X_test = scaler.transform(test.drop(columns=['id']))

# Balancear as classes com SMOTE
smote = SMOTE(random_state=RANDOM_STATE)
X_train_res, y_train_res = smote.fit_resample(X_train, y_train)

# Verificar a nova distribuição das classes após o SMOTE
sns.countplot(x=y_train_res)
plt.title("Distribuição das Classes Após SMOTE")
plt.show()




# In[7]:


# Verificar se há valores ausentes ou infinitos nos dados
def check_data(data, name):
    print(f"Verificando o conjunto {name}...")
    print(f"Valores ausentes: {pd.DataFrame(data).isnull().sum().sum()}")
    print(f"Valores infinitos: {np.isinf(data).sum()}")
    print()

check_data(X_train_res, "X_train_res")
check_data(X_val, "X_val")
check_data(X_test, "X_test")

# Substituir valores ausentes ou infinitos, se necessário
X_train_res = np.nan_to_num(X_train_res, nan=np.nanmean(X_train_res))
X_val = np.nan_to_num(X_val, nan=np.nanmean(X_val))
X_test = np.nan_to_num(X_test, nan=np.nanmean(X_test))

X_train_res = np.where(np.isinf(X_train_res), np.finfo(np.float64).max, X_train_res)
X_val = np.where(np.isinf(X_val), np.finfo(np.float64).max, X_val)
X_test = np.where(np.isinf(X_test), np.finfo(np.float64).max, X_test)


# In[8]:


# Definir o espaço de hiperparâmetros para Extremely Randomized Trees
param_grid_etr = {
    'n_estimators': [100, 200, 300],      # Número de árvores no ensemble
    'max_depth': [10, 20, None],          # Profundidade máxima da árvore
    'min_samples_split': [2, 5, 10],      # Número mínimo de amostras para dividir um nó
    'min_samples_leaf': [1, 2, 4],        # Número mínimo de amostras em uma folha
    'max_features': ['sqrt', 'log2', None]  # Número de features a serem consideradas em cada split
}

# Ajuste de hiperparâmetros com RandomizedSearchCV para Extremely Randomized Trees
randomized_search_etr = RandomizedSearchCV(
    estimator=ExtraTreesClassifier(random_state=RANDOM_STATE),
    param_distributions=param_grid_etr,
    n_iter=20,  # Testar 20 combinações de parâmetros
    cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE),  # Validação cruzada estratificada
    scoring='accuracy',  # Métrica de avaliação
    verbose=2,
    n_jobs=-1  # Usar todos os processadores disponíveis
)

# Ajustar os hiperparâmetros no conjunto de treino balanceado para Extremely Randomized Trees
randomized_search_etr.fit(X_train_res, y_train_res)

# Obter o melhor modelo encontrado para Extremely Randomized Trees
best_model_etr = randomized_search_etr.best_estimator_

# Exibir os melhores parâmetros e o score da validação cruzada para Extremely Randomized Trees
print("Melhores parâmetros encontrados (Extremely Randomized Trees):", randomized_search_etr.best_params_)
print("Melhor score na validação cruzada (Extremely Randomized Trees):", randomized_search_etr.best_score_)


# In[9]:


# Avaliar o desempenho no conjunto de validação para Extremely Randomized Trees
y_pred_etr = best_model_etr.predict(X_val)
print("Accuracy na validação (Extremely Randomized Trees):", accuracy_score(y_val, y_pred_etr))
print("\nRelatório de Classificação (Extremely Randomized Trees):\n", classification_report(y_val, y_pred_etr))
print("\nMatriz de Confusão (Extremely Randomized Trees):\n", confusion_matrix(y_val, y_pred_etr))


# In[10]:


# Fazer predições no conjunto de teste para Extremely Randomized Trees
test_predictions_etr = best_model_etr.predict(X_test)

# Criar o arquivo de submissão para Extremely Randomized Trees
submission_etr = pd.DataFrame({
    'id': test['id'],
    'Floresta': test_predictions_etr
})
submission_etr.to_csv('submission_ExtraTrees.csv', index=False)

print("Arquivo de submissão criado: submission_ExtraTrees.csv")


# In[ ]:




