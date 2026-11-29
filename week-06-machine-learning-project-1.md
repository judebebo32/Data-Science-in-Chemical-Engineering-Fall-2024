# Week 6: Machine Learning Project 1

> **Oct 7** · Machine learning project 1 · HW 5

## Topics and class activities

- End-to-end ML workflow on a chemical engineering dataset: EDA, preprocessing, model selection, evaluation
- Cross-validation and hyperparameter tuning (grid search)
- Comparing several models on training and test data
- Interpreting models with feature importance and partial dependence plots

## Reading and resources

- [scikit-learn User Guide: supervised learning](https://scikit-learn.org/stable/supervised_learning.html)
- [scikit-learn: partial dependence and ICE plots](https://scikit-learn.org/stable/modules/partial_dependence.html)
- [scikit-learn: cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html)

## Learning objectives

By the end of this week you should be able to:

1. Build and compare at least four regression models on one dataset.
2. Use k-fold cross-validation and grid search to tune a model.
3. Interpret how each input affects the output with partial dependence plots.
4. Report model performance honestly on both training and test data.
## Course notebook

Work through **Section 4: Introduction to Machine Learning (cross-validation)** of the course notebook.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/judebebo32/Data-Science-in-Chemical-Engineering-Fall-2024/blob/main/notebooks/DataScienceInChemE.ipynb)

## Datasets

{% file src="../.gitbook/assets/gasification_dataset.xlsx" %}
Biomass gasification dataset (train, test and evaluation sheets)
{% endfile %}

{% file src="../.gitbook/assets/chemical_looping_dataset.xlsx" %}
Chemical looping dataset
{% endfile %}

{% file src="../.gitbook/assets/hydrogen_storage_dataset.xlsx" %}
Hydrogen storage materials dataset
{% endfile %}

{% hint style="info" %}
Practice datasets for the ML project are below. Pick one, then follow the workflow in Section 4 of the course notebook.
{% endhint %}

## Videos

*Public videos selected to support this week's topics.*

{% embed url="https://www.youtube.com/watch?v=fSytzGwwBVw" %}
Machine Learning Fundamentals: Cross Validation (StatQuest)
{% endembed %}

{% embed url="https://www.youtube.com/watch?v=uQQa3wQgG_s" %}
Partial Dependence Plots: opening the black box (ritvikmath)
{% endembed %}
