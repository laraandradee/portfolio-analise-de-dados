# Trabalho de Fundamentos de Machine Learning
# Classificação de Tumores de Mama usando Support Vector Machines (SVM)
# Aluna: Lara Ferreira Andrade

# Importando as bibliotecas necessárias
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import classification_report, confusion_matrix
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. CARREGANDO O DATASET
print("="*60)
print("1. CARREGANDO O DATASET DE CÂNCER DE MAMA")
print("="*60)

# Carrega o dataset
data = load_breast_cancer()

# Criando um DataFrame para melhor visualização
df = pd.DataFrame(data.data, columns=data.feature_names)
df['target'] = data.target

print(f"\nDimensões do dataset: {df.shape}")
print(f"Número de amostras: {len(df)}")
print(f"Número de atributos: {len(data.feature_names)}")
print(f"\nClasses:")
print(f"  0 = Maligno: {sum(data.target == 0)} casos")
print(f"  1 = Benigno: {sum(data.target == 1)} casos")

print("\nPrimeiras linhas do dataset:")
print(df.head())

# 2. PREPARAÇÃO DOS DADOS
print("\n" + "="*60)
print("2. PREPARAÇÃO DOS DADOS")
print("="*60)

# Separando features (X) e target (y)
X = data.data
y = data.target

# Dividindo em treino (70%) e teste (30%)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

print(f"\nConjunto de treino: {X_train.shape[0]} amostras")
print(f"Conjunto de teste: {X_test.shape[0]} amostras")

# 3. NORMALIZAÇÃO DOS DADOS (ESSENCIAL PARA SVM)
print("\n" + "="*60)
print("3. NORMALIZAÇÃO DOS DADOS")
print("="*60)

# Criando o normalizador (StandardScaler)
scaler = StandardScaler()

# Ajustando o scaler nos dados de treino e transformando
X_train_scaled = scaler.fit_transform(X_train)

# Transformando os dados de teste (usando os parâmetros do treino)
X_test_scaled = scaler.transform(X_test)

print("\nDados normalizados com sucesso!")
print(f"Média após normalização (treino): {X_train_scaled.mean():.6f}")
print(f"Desvio padrão após normalização (treino): {X_train_scaled.std():.6f}")

# 4. CRIAÇÃO E TREINAMENTO DO MODELO SVM
print("\n" + "="*60)
print("4. TREINAMENTO DO MODELO SVM")
print("="*60)

# Criando o modelo SVM com kernel RBF (Radial Basis Function)
svm_model = SVC(kernel='rbf', C=1.0, gamma='scale', random_state=42)

print("\nParâmetros do modelo:")
print(f"  Kernel: {svm_model.kernel}")
print(f"  C: {svm_model.C}")
print(f"  Gamma: {svm_model.gamma}")

# Treinando o modelo
print("\nTreinando o modelo...")
svm_model.fit(X_train_scaled, y_train)
print("Modelo treinado com sucesso!")

# 5. TESTANDO O MODELO
print("\n" + "="*60)
print("5. AVALIAÇÃO DO MODELO")
print("="*60)

# Fazendo predições no conjunto de teste
y_pred = svm_model.predict(X_test_scaled)

# Calculando a acurácia
train_score = svm_model.score(X_train_scaled, y_train)
test_score = svm_model.score(X_test_scaled, y_test)

print(f"\nAcurácia no conjunto de treino: {train_score*100:.2f}%")
print(f"Acurácia no conjunto de teste: {test_score*100:.2f}%")

# 6. RELATÓRIO DE CLASSIFICAÇÃO
print("\n" + "="*60)
print("6. RELATÓRIO DE CLASSIFICAÇÃO")
print("="*60)

print("\n", classification_report(
    y_test, y_pred, 
    target_names=['Maligno', 'Benigno'],
    digits=4
))

# 7. MATRIZ DE CONFUSÃO
print("\n" + "="*60)
print("7. MATRIZ DE CONFUSÃO")
print("="*60)

# Calculando a matriz de confusão
cm = confusion_matrix(y_test, y_pred)

print("\nMatriz de Confusão (formato numérico):")
print(cm)
print("\nInterpretação:")
print(f"  Verdadeiros Negativos (Maligno corretamente identificado): {cm[0,0]}")
print(f"  Falsos Positivos (Maligno identificado como Benigno): {cm[0,1]}")
print(f"  Falsos Negativos (Benigno identificado como Maligno): {cm[1,0]}")
print(f"  Verdadeiros Positivos (Benigno corretamente identificado): {cm[1,1]}")

# Visualizando a matriz de confusão
plt.figure(figsize=(8, 6))
sns.heatmap(
    cm, 
    annot=True, 
    fmt='d', 
    cmap='Blues',
    xticklabels=['Maligno', 'Benigno'],
    yticklabels=['Maligno', 'Benigno'],
    cbar_kws={'label': 'Contagem'}
)
plt.title('Matriz de Confusão - Classificação de Tumores de Mama', fontsize=14, fontweight='bold')
plt.ylabel('Classe Real', fontsize=12)
plt.xlabel('Classe Predita', fontsize=12)
plt.tight_layout()
plt.show()

# 8. CONCLUSÃO
print("\n" + "="*60)
print("8. CONCLUSÃO")
print("="*60)
print("\nO modelo SVM foi treinado e testado com sucesso!")
print(f"Acurácia final: {test_score*100:.2f}%")
print("\nO modelo demonstrou boa capacidade de classificação entre")
print("tumores benignos e malignos, utilizando Support Vector Machines")
print("com dados normalizados, conforme solicitado.")
print("="*60)