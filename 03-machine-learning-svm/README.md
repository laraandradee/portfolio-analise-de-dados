# Classificação de tumores de mama com SVM

Disciplina: Fundamentos de Machine Learning. Dados: Breast Cancer Wisconsin (Diagnostic), incluído no scikit-learn (569 amostras, 30 atributos).

Pipeline: divisão estratificada 70/30, padronização ajustada apenas no treino e SVC com kernel RBF.

```bash
pip install scikit-learn pandas matplotlib seaborn
python svm_breast_cancer.py
```

## Resultados (conjunto de teste, 171 amostras)

| Métrica | Valor |
|---|---|
| Acurácia | 97,66% |
| Recall da classe maligna | 96,88% (62 de 64) |
| Precisão da classe maligna | 96,88% |

![Matriz de confusão](matriz-de-confusao.png)

Obtidos com `random_state=42` e scikit-learn 1.9.1.

**Limitações:** uma única divisão treino/teste, sem validação cruzada nem ajuste de hiperparâmetros. É um exercício acadêmico, sem validade para uso clínico.

---

**English:** RBF-kernel SVM on the scikit-learn breast cancer dataset. Test accuracy 97.66%, malignant recall 96.88%, single stratified split. Not for clinical use.
