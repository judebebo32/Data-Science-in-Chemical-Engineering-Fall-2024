# Week 7–8: Generative AI with LangChain

> **Oct 14 and Oct 21** · Generative AI with LangChain · HW 6

## Topics and class activities

- Generative models: GANs, variational autoencoders, diffusion and large language models
- The transformer: tokenization, embeddings, positional encoding, self-attention and layer stacking
- How GPT models are pre-trained and fine-tuned
- Building LLM applications with LangChain: prompts, chains, memory and retrieval
- Class exercise on transformers and GPTs (with solutions)

## Reading and resources

- [The Illustrated Transformer (Jay Alammar)](https://jalammar.github.io/illustrated-transformer/)
- [Attention Is All You Need (Vaswani et al., 2017)](https://arxiv.org/abs/1706.03762)
- [LangChain documentation: introduction](https://python.langchain.com/docs/introduction/)
- [OpenAI API quickstart](https://platform.openai.com/docs/quickstart)

## Learning objectives

By the end of this week you should be able to:

1. Explain how self-attention lets a transformer use context.
2. Describe the difference between encoder, decoder and encoder–decoder models.
3. Call an LLM from Python and keep your API key out of your code.
4. Build a simple LangChain chain that answers questions about your own data.

## Course materials

{% file src="../.gitbook/assets/week-07-lecture-7-generative-ai-and-transformers.pdf" %}
Lecture: Lecture 7: Generative AI and transformers
{% endfile %}

{% file src="../.gitbook/assets/week-07-class-exercise-transformers-and-gpts.pdf" %}
Activity: Class exercise: transformers and GPTs
{% endfile %}

{% file src="../.gitbook/assets/week-07-class-exercise-solutions-transformers-and-gpts.pdf" %}
Solutions: Class exercise solutions: transformers and GPTs
{% endfile %}

## Course notebook

Work through **Section 8: Transformers and GPTs, and Section 9: LangChain** of the course notebook.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/judebebo32/Data-Science-in-Chemical-Engineering-Fall-2024/blob/main/notebooks/DataScienceInChemE.ipynb)

## Datasets

{% file src="../.gitbook/assets/coffee_recommendation_dataset.xlsx" %}
Coffee recommendation dataset (Friday LangChain workshop)
{% endfile %}

{% hint style="info" %}
Never paste an API key into a notebook you share. In Colab, store it with the Secrets panel (the key icon) and read it with `google.colab.userdata`.
{% endhint %}

## Videos

*Public videos selected to support this week's topics.*

{% embed url="https://www.youtube.com/watch?v=LPZh9BOjkQs" %}
Large Language Models explained briefly (3Blue1Brown)
{% endembed %}

{% embed url="https://www.youtube.com/watch?v=wjZofJX0v4M" %}
Transformers, the tech behind LLMs (3Blue1Brown)
{% endembed %}

{% embed url="https://www.youtube.com/watch?v=eMlx5fFNoYc" %}
Attention in transformers, step by step (3Blue1Brown)
{% endembed %}

{% embed url="https://www.youtube.com/watch?v=zjkBMFhNj_g" %}
Intro to Large Language Models (Andrej Karpathy)
{% endembed %}

{% embed url="https://www.youtube.com/watch?v=1bUy-1hGZpI" %}
What is LangChain? (IBM Technology)
{% endembed %}

{% embed url="https://www.youtube.com/watch?v=mrjq3lFz23s" %}
LangChain explained in 15 minutes (Tech With Tim)
{% endembed %}
