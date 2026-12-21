#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, RepeatedStratifiedKFold, GridSearchCV

from imblearn.over_sampling import SMOTE  # Para balanceamento de classes

# Configuração para reprodutibilidade
RANDOM_STATE = 42

# Carregar os dados
train_path = "classificacao-florestas/train.csv"
test_path = "classificacao-florestas/test.csv"


train = pd.read_csv(train_path)
test = pd.read_csv(test_path)

# Criar nova feature: diferença entre dh_agua e dv_agua
train['diff_dh_dv'] = train['dh_agua'] - train['dv_agua']
test['diff_dh_dv'] = test['dh_agua'] - test['dv_agua']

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


# In[3]:


# Definir o espaço de hiperparâmetros para Random Forest
param_grid_rf = {
    'n_estimators': [100, 200, 300, 500],
    'max_depth': [10, 20, 30, 50, None],
    'min_samples_split': [2, 5, 10],
    'min_samples_leaf': [1, 2, 4],
    'max_features': ['sqrt', 'log2']
}

# Validação cruzada com métricas mais robustas
grid_search_rf = GridSearchCV(
    estimator=RandomForestClassifier(random_state=RANDOM_STATE, class_weight='balanced'),
    param_grid=param_grid_rf,
    cv=RepeatedStratifiedKFold(n_splits=5, n_repeats=3, random_state=RANDOM_STATE),
    scoring='f1_macro',  # Alterado para f1_macro
    n_jobs=-1,
    verbose=2
)

# Treinamento e avaliação
grid_search_rf.fit(X_train_res, y_train_res)
best_model_rf = grid_search_rf.best_estimator_


# In[ ]:





# In[4]:


# Avaliar o desempenho no conjunto de validação
y_pred_rf = best_model_rf.predict(X_val)
print("Accuracy na validação (Random Forest):", accuracy_score(y_val, y_pred_rf))
print("\nRelatório de Classificação (Random Forest):\n", classification_report(y_val, y_pred_rf))
print("\nMatriz de Confusão (Random Forest):\n", confusion_matrix(y_val, y_pred_rf))


# In[5]:


# Fazer predições no conjunto de teste
test_predictions_rf = best_model_rf.predict(X_test)

# Criar o arquivo de submissão
submission_rf = pd.DataFrame({
    'id': test['id'],
    'Floresta': test_predictions_rf
})
submission_rf.to_csv('submission_random_forest.csv', index=False)

print("Arquivo de submissão criado: submission_random_forest2.csv")


# In[ ]:





# In[ ]:




