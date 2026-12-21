#!/usr/bin/env python
# coding: utf-8

# In[7]:


import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import xgboost as xgb

from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split, StratifiedKFold, GridSearchCV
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



# In[8]:


# Definir o espaço de hiperparâmetros para XGBoost
param_grid_xgb = {
    'n_estimators': [100, 200, 300],
    'max_depth': [3, 6, 9],
    'learning_rate': [0.01, 0.1, 0.3],
    'subsample': [0.7, 0.8, 0.9]
}

# Ajuste de hiperparâmetros com GridSearchCV para XGBoost
grid_search_xgb = GridSearchCV(
    estimator=xgb.XGBClassifier(random_state=RANDOM_STATE, eval_metric='logloss'),
    param_grid=param_grid_xgb,
    cv=StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE),  # Validação cruzada estratificada
    scoring='accuracy',
    n_jobs=-1,
    verbose=2
)

# Ajustar os hiperparâmetros no conjunto de treino balanceado para XGBoost
grid_search_xgb.fit(X_train_res, y_train_res)

# Obter o melhor modelo encontrado para XGBoost
best_model_xgb = grid_search_xgb.best_estimator_

# Exibir os melhores parâmetros e o score da validação cruzada para XGBoost
print(f"Melhores Hiperparâmetros (XGBoost): {grid_search_xgb.best_params_}")
print(f"Melhor score na validação cruzada (XGBoost): {grid_search_xgb.best_score_}")

# Avaliar o desempenho no conjunto de validação para XGBoost
y_pred_xgb = best_model_xgb.predict(X_val)
print("Accuracy na validação (XGBoost):", accuracy_score(y_val, y_pred_xgb))
print("\nRelatório de Classificação (XGBoost):\n", classification_report(y_val, y_pred_xgb))
print("\nMatriz de Confusão (XGBoost):\n", confusion_matrix(y_val, y_pred_xgb))


# In[9]:


# Fazer predições no conjunto de teste para XGBoost
test_predictions_xgb = best_model_xgb.predict(X_test)

# Criar o arquivo de submissão para XGBoost
submission_xgb = pd.DataFrame({
    'id': test['id'],
    'Floresta': test_predictions_xgb
})
submission_xgb.to_csv('submission_XGBoost2.csv', index=False)

print("Arquivo de submissão criado: submission_xgboost.csv")


# In[ ]:




