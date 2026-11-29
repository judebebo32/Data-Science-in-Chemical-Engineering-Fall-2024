import os, sys, json, re
OUT = sys.argv[1]
PROFILE = "https://www.judeokolie.com"
YT = "https://www.youtube.com/watch?v="
A = ".gitbook/assets"
REPO = "judebebo32/Data-Science-in-Chemical-Engineering-Fall-2024"
COLAB = f"https://colab.research.google.com/github/{REPO}/blob/main/notebooks/DataScienceInChemE.ipynb"
NB = "the course notebook"

R_TP = "[Think Python, 3rd ed. (Allen Downey, free online)](https://allendowney.github.io/ThinkPython/)"
R_ABS = "[Automate the Boring Stuff with Python (Al Sweigart, free online)](https://automatetheboringstuff.com/)"
R_PYCSE = "[pycse: Python Computations in Science and Engineering (John Kitchin)](https://kitchingroup.cheme.cmu.edu/pycse/)"
R_PDH = "[Python Data Science Handbook (Jake VanderPlas, free online)](https://jakevdp.github.io/PythonDataScienceHandbook/)"
R_PANDAS = "[pandas: Getting started tutorials](https://pandas.pydata.org/docs/getting_started/intro_tutorials/index.html)"
R_SNS = "[seaborn tutorial](https://seaborn.pydata.org/tutorial.html)"
R_100 = "[The Hundred-Page Machine Learning Book (Andriy Burkov, read-first site)](https://themlbook.com/)"
R_SKL = "[scikit-learn User Guide: supervised learning](https://scikit-learn.org/stable/supervised_learning.html)"
R_ISL = "[An Introduction to Statistical Learning with Python (free PDF)](https://www.statlearning.com/)"
R_COLAB = "[Welcome to Colaboratory (Google)](https://colab.research.google.com/notebooks/intro.ipynb)"
R_IGUIDE = "[NSF I-GUIDE Platform: Introduction to Python](https://platform.i-guide.io/)"
R_GIT = "[GitHub Docs: Get started](https://docs.github.com/en/get-started)"
R_ST = "[Streamlit documentation](https://docs.streamlit.io/)"
R_HF = "[Hugging Face Spaces documentation](https://huggingface.co/docs/hub/spaces)"
R_LC = "[LangChain documentation: introduction](https://python.langchain.com/docs/introduction/)"
R_OAI = "[OpenAI API quickstart](https://platform.openai.com/docs/quickstart)"
R_ILL = "[The Illustrated Transformer (Jay Alammar)](https://jalammar.github.io/illustrated-transformer/)"
R_AIAYN = "[Attention Is All You Need (Vaswani et al., 2017)](https://arxiv.org/abs/1706.03762)"
R_DEON = "[Deon: an ethics checklist for data scientists (DrivenData)](https://deon.drivendata.org/)"
R_DEONEX = "[Deon: examples of ethical issues in data science](https://deon.drivendata.org/examples/)"
R_A11Y = "[W3C Web Accessibility Initiative: introduction to accessibility](https://www.w3.org/WAI/fundamentals/accessibility-intro/)"
R_PDP = "[scikit-learn: partial dependence and ICE plots](https://scikit-learn.org/stable/modules/partial_dependence.html)"
R_PCA = "[scikit-learn: PCA](https://scikit-learn.org/stable/modules/decomposition.html#pca)"

def D(f, label):  # dataset
    return (f, label)

# Weeks follow the syllabus schedule table. files: (src pdf, label, kind)
WEEKS = [
 dict(n="1", slug="week-01a-data-science-and-chemical-engineering", date="Aug 26", title="Data Science and Chemical Engineering",
      sched="The basics of data science and chemical engineering",
      read=[R_COLAB, "Read the two papers listed in Homework 1 (links in the lecture slides)"],
      topics=["Course overview, grading and class structure (Monday lectures, Wednesday problem solving, Friday coding labs)",
              "What data science is and who a data scientist is",
              "Why chemical engineers should care about data science: process optimization, materials discovery, simulation and supply chains",
              "Getting started with Google Colab",
              "Test 1 (in class, Aug 28): solve your Rubik's cube and explain your algorithm"],
      obj=["Describe data science as the overlap of data management, statistics, machine learning and visualization.",
           "Give examples of where data-driven methods are used in chemical engineering.",
           "Open, run and save a notebook in Google Colab and load a dataset with pandas.",
           "Explain a step-by-step procedure (an algorithm) clearly enough that someone else could follow it."],
      files=[("lecture01.pdf", "Lecture 1: Data science in chemical engineering", "Lecture")],
      nb="Section 1: Foundations of Data Science",
      videos=[("4emvpk358i8", "5 Ways Machine Learning is Changing Chemical Engineering (Chemical Engineering Guy)"),
              ("5sgJsCah9bs", "Google Colab for Python Beginners: Visually Explained")]),
 dict(n="1", slug="week-01b-overview-of-python", date="Sep 2", title="Overview of Python Programming",
      sched="Overview of Python programming · HW 1 due",
      read=[R_TP + ", chapters 1–5", R_ABS + ", chapters 1–3", R_IGUIDE],
      topics=["A brief history of Python and how to install it (or skip installing with Colab)",
              "Variables, data types, comparison and logical operators",
              "Decision statements, loops, lists, tuples, dictionaries and strings",
              "Functions and Python libraries (NumPy, pandas, Matplotlib)",
              "First look at exploratory data analysis with the biomass gasification dataset",
              "Friday lab: basic Python programs"],
      obj=["Write Python programs that use variables, conditionals, loops and functions.",
           "Choose between lists, tuples and dictionaries for a given task.",
           "Import a library and read an Excel file into a pandas DataFrame.",
           "Discuss the role of data science in chemical engineering (Homework 1)."],
      files=[("lecture02_python.pdf", "Lecture 2: Python overview", "Lecture"),
             ("workshop1.pdf", "Lab 1: Basic Python programs", "Workshop"),
             ("hw01.pdf", "Homework 1: Data science in chemical engineering", "Homework")],
      data=[D("biomass_gasification_dataset.xlsx", "Biomass gasification dataset (used in Lecture 2 and Lab 3)")],
      nb="Section 2: Introduction to Python (exercises 2.1–2.7 with answer key)",
      videos=[("rfscVS0vtbw", "Learn Python: Full Course for Beginners (freeCodeCamp)"),
              ("ZyhVh-qRZPA", "pandas Tutorial Part 1: Getting started and loading data (Corey Schafer)")]),
 dict(n="2", slug="week-02-data-preprocessing", date="Sep 9", title="Data Preprocessing",
      sched="Data preprocessing · HW 2",
      read=[R_PDH + ", chapter 3 (Data Manipulation with pandas)", R_PANDAS],
      topics=["Handling missing values and duplicates", "Correcting errors and detecting outliers (Tukey's fences)",
              "Standardization, normalization and feature engineering", "Data reduction and one-hot encoding",
              "Friday labs: data preprocessing in Python and the biomass gasification dataset"],
      obj=["Find and handle missing, duplicate and out-of-range values in a dataset.",
           "Detect outliers with box plots and the interquartile-range rule.",
           "Scale numeric features and encode categorical ones.",
           "Prepare a raw chemical engineering dataset for analysis."],
      files=[("lecture03.pdf", "Lecture 3: Data preprocessing", "Lecture"),
             ("workshop2.pdf", "Lab 2: Data preprocessing in Python", "Workshop"),
             ("workshop3.pdf", "Lab 3: Biomass gasification", "Workshop"),
             ("hw02.pdf", "Homework 2: Python basics and preprocessing", "Homework")],
      data=[D("biomass_gasification_dataset.xlsx", "Biomass gasification dataset")],
      nb="Section 3: Exploratory Data Analysis (exercises 3.1–3.3)",
      videos=[("KdmPHEnPJPs", "pandas Tutorial Part 9: Cleaning data and handling missing values (Corey Schafer)"),
              ("HMOI_lkzW08", "StatQuest: PCA main ideas in 5 minutes")]),
 dict(n="3", slug="week-03-data-mining-and-visualization", date="Sep 16", title="Data Mining and Visualization",
      sched="Data mining and visualization · HW 3",
      read=[R_PDH + ", chapter 4 (Visualization with Matplotlib)", R_SNS],
      topics=["Summary statistics and correlation analysis", "Histograms, box plots, scatter plots, pair plots and heat maps",
              "Principal component analysis for exploring high-dimensional data",
              "Friday lab: predicting the minimum selling price of sustainable aviation fuel (SAF)",
              "Homework 3: oxygen transfer rate in an aeration tank, built as a small app"],
      obj=["Compute and interpret descriptive statistics and correlations.",
           "Pick a plot type that answers a specific question about the data.",
           "Use PCA to reduce and visualize a multivariable dataset.",
           "Carry out a complete EDA on a techno-economic dataset."],
      files=[("workshop4.pdf", "Lab 4: Minimum selling price of sustainable aviation fuel", "Workshop"),
             ("workshop5.pdf", "Homework 3: Oxygen transfer rate app", "Homework")],
      data=[D("saf_dataset.xlsx", "Sustainable aviation fuel (SAF) dataset")],
      nb="Section 3: Exploratory Data Analysis (exercises 3.4–3.6 with answer key)",
      videos=[("xi0vhXFPegw", "Exploratory Data Analysis with pandas (Rob Mulla)"),
              ("7Lc2AxiM17o", "Learn Matplotlib in 30 Minutes (Tech With Tim)"),
              ("FgakZw6K1QQ", "StatQuest: Principal Component Analysis, step by step")]),
 dict(n="4", slug="week-04-individual-python-project", date="Sep 23", title="Individual Project in Python",
      sched="Individual project in Python · Test 2 (Sep 25)",
      read=[R_ABS + ", chapters 13–15 (Excel, Word and PDF automation)", R_PYCSE],
      topics=["Individual project options: automated lab-report generation, a business chatbot, a professor-evaluation system, a student-learning tracker",
              "Planning a Python project: data import, calculations, plots and report generation",
              "A first look at machine learning: types of learning",
              "Test 2 (Sep 25)"],
      obj=["Scope a small Python project and break it into steps.",
           "Automate a repetitive engineering task (calculations, plots, a report) with Python.",
           "Use text-processing tools (NLTK, TextBlob) for simple chatbots or sentiment analysis."],
      files=[("lecture04.pdf", "Lecture 4: Individual Python project and introduction to ML", "Lecture"),
             ("indiv_python_project.pdf", "Individual Python project: brief and project options", "Project brief")],
      videos=[("D0D4Pa22iG0", "Streamlit: the fastest way to build Python apps? (pixegami)")]),
 dict(n="5", slug="week-05-introduction-to-machine-learning", date="Sep 30", title="Introduction to Machine Learning",
      sched="Introduction to machine learning · HW 4",
      read=[R_100 + ", chapters 1–3", R_ISL + ", chapters 2–3", R_SKL],
      topics=["Supervised, unsupervised, semi-supervised and reinforcement learning",
              "Regression and classification: linear and polynomial regression, decision trees, random forests, SVM, k-NN",
              "Ensemble methods: bagging and boosting", "Overfitting, underfitting and train/test splits",
              "Metrics: R², RMSE and MAE", "Class game: machine-learning flashcards"],
      obj=["Tell supervised from unsupervised problems and pick a suitable model family.",
           "Split data into training and test sets and explain why.",
           "Train and evaluate a regression model with scikit-learn.",
           "Recognize overfitting and underfitting from training and test scores."],
      files=[("lecture05.pdf", "Lecture 5: Machine learning", "Lecture"),
             ("flashcards_updated.pdf", "Class activity: machine-learning flashcards", "Activity")],
      nb="Section 4: Introduction to Machine Learning (linear regression, random forest, train/test split)",
      videos=[("Gv9_4yMHFhI", "A Gentle Introduction to Machine Learning (StatQuest)"),
              ("J4Wdy0Wc_xQ", "StatQuest: Random Forests Part 1"),
              ("ukZn2RJb7TU", "Hands-on linear regression with scikit-learn (Ryan & Matt Data Science)")]),
 dict(n="6", slug="week-06-machine-learning-project-1", date="Oct 7", title="Machine Learning Project 1",
      sched="Machine learning project 1 · HW 5",
      read=[R_SKL, R_PDP, "[scikit-learn: cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html)"],
      topics=["End-to-end ML workflow on a chemical engineering dataset: EDA, preprocessing, model selection, evaluation",
              "Cross-validation and hyperparameter tuning (grid search)",
              "Comparing several models on training and test data",
              "Interpreting models with feature importance and partial dependence plots"],
      obj=["Build and compare at least four regression models on one dataset.",
           "Use k-fold cross-validation and grid search to tune a model.",
           "Interpret how each input affects the output with partial dependence plots.",
           "Report model performance honestly on both training and test data."],
      files=[],
      data=[D("gasification_dataset.xlsx", "Biomass gasification dataset (train, test and evaluation sheets)"),
            D("chemical_looping_dataset.xlsx", "Chemical looping dataset"),
            D("hydrogen_storage_dataset.xlsx", "Hydrogen storage materials dataset")],
      nb="Section 4: Introduction to Machine Learning (cross-validation)",
      videos=[("fSytzGwwBVw", "Machine Learning Fundamentals: Cross Validation (StatQuest)"),
              ("uQQa3wQgG_s", "Partial Dependence Plots: opening the black box (ritvikmath)")],
      note="Practice datasets for the ML project are below. Pick one, then follow the workflow in Section 4 of the course notebook."),
 dict(n="7–8", slug="week-07-08-generative-ai-with-langchain", date="Oct 14 and Oct 21", title="Generative AI with LangChain",
      sched="Generative AI with LangChain · HW 6",
      read=[R_ILL, R_AIAYN, R_LC, R_OAI],
      topics=["Generative models: GANs, variational autoencoders, diffusion and large language models",
              "The transformer: tokenization, embeddings, positional encoding, self-attention and layer stacking",
              "How GPT models are pre-trained and fine-tuned",
              "Building LLM applications with LangChain: prompts, chains, memory and retrieval",
              "Class exercise on transformers and GPTs (with solutions)"],
      obj=["Explain how self-attention lets a transformer use context.",
           "Describe the difference between encoder, decoder and encoder–decoder models.",
           "Call an LLM from Python and keep your API key out of your code.",
           "Build a simple LangChain chain that answers questions about your own data."],
      files=[("lecture07.pdf", "Lecture 7: Generative AI and transformers", "Lecture"),
             ("gpts_exercise.pdf", "Class exercise: transformers and GPTs", "Activity"),
             ("gpts_exercise_solutions.pdf", "Class exercise solutions: transformers and GPTs", "Solutions")],
      data=[D("coffee_recommendation_dataset.xlsx", "Coffee recommendation dataset (Friday LangChain workshop)")],
      nb="Section 8: Transformers and GPTs, and Section 9: LangChain",
      videos=[("LPZh9BOjkQs", "Large Language Models explained briefly (3Blue1Brown)"),
              ("wjZofJX0v4M", "Transformers, the tech behind LLMs (3Blue1Brown)"),
              ("eMlx5fFNoYc", "Attention in transformers, step by step (3Blue1Brown)"),
              ("zjkBMFhNj_g", "Intro to Large Language Models (Andrej Karpathy)"),
              ("1bUy-1hGZpI", "What is LangChain? (IBM Technology)"),
              ("mrjq3lFz23s", "LangChain explained in 15 minutes (Tech With Tim)")],
      note="Never paste an API key into a notebook you share. In Colab, store it with the Secrets panel (the key icon) and read it with `google.colab.userdata`."),
 dict(n="9", slug="week-09-github-and-hugging-face", date="Oct 28", title="GitHub and Hugging Face",
      sched="Using GitHub and Hugging Face · HW 7",
      read=[R_GIT, R_ST, R_HF],
      topics=["Version control with Git and GitHub: repositories, commits, README files",
              "Building a graphical user interface for an ML model with Streamlit",
              "Deploying the app on Hugging Face Spaces",
              "In-class activity: predicting forest wildfires with a multi-output model and a GUI"],
      obj=["Create a GitHub repository with a clear README and push your notebook and app to it.",
           "Save a trained model and load it in a Streamlit app.",
           "Deploy a Streamlit app to Hugging Face Spaces and share the link.",
           "Build and evaluate a multiple-output regression model."],
      files=[("forest_fire_assignment.pdf", "In-class activity: predicting forest wildfires with ML and a GUI", "Activity")],
      data=[D("wildfire_prediction_dataset.xlsx", "Wildfire prediction dataset (with missing values and outliers)")],
      nb="Section 5: GitHub, and Section 6: Deploying a GUI",
      videos=[("RGOj5yH7evk", "Git and GitHub for Beginners: Crash Course (freeCodeCamp)"),
              ("8M20LyCZDOY", "How to build a simple ML web app with Streamlit (Data Professor)"),
              ("3bSVKNKb_PY", "Build and deploy a machine learning app in 2 minutes (Hugging Face)")]),
 dict(n="10", slug="week-10-pharmaceutical-removal-with-ml", date="Nov 4", title="Predicting Pharmaceutical Removal from Wastewater with ML",
      sched="Prediction of pharmaceutical removal from wastewater with ML · HW 8 · Test 3 (Nov 6)",
      read=[R_SKL, R_PCA],
      topics=["Case study: predicting how well treatment processes remove pharmaceuticals from wastewater",
              "Feature selection, scaling and model comparison on a real research dataset",
              "Test 3 (Nov 6): Python, preprocessing and machine-learning fundamentals"],
      obj=["Apply the full ML workflow to an environmental chemical engineering problem.",
           "Choose features and metrics suited to the question being asked.",
           "Review Python, preprocessing and ML fundamentals for Test 3."],
      files=[("test3.pdf", "Test 3 (questions only)", "Test")],
      nb="Section 4: Introduction to Machine Learning",
      videos=[("Kdsp6soqA7o", "Machine Learning Fundamentals: The Confusion Matrix (StatQuest)")]),
 dict(n="11", slug="week-11-team-project-and-applications", date="Nov 11", title="Team Project Debrief and ML Applications",
      sched="Team project debrief and lectures · HW 9",
      read=["[Machine learning in chemical engineering: strengths, weaknesses, opportunities and threats (Dobbelaere et al., *Engineering*, 2021)](https://doi.org/10.1016/j.eng.2021.03.019)"],
      topics=["Team project debrief",
              "Application lectures: prediction of wind power; crystal structure of Li-ion battery materials; solving a Rubik's cube with ML; minimum selling price of biofuels",
              "Research example: a Streamlit app for microgrid energy-demand prediction"],
      obj=["Explain how ML is applied in energy and materials research.",
           "Read a research ML workflow and identify its data, model and evaluation choices.",
           "Plan the team project around a clear problem statement."],
      files=[],
      nb="Section 11: Machine Learning Projects in Chemical Engineering Research",
      videos=[("py24xUsil7M", "Machine Learning in Chemical Engineering: AI applications every engineer should know")]),
 dict(n="12", slug="week-12-team-project-work-week", date="Nov 18", title="Team Project Work Week",
      sched="Team project work week",
      read=[R_LC],
      topics=["Team project: collect data from a live activity (Hooplers arcade games), clean it, build a predictive model and a LangChain conversational assistant",
              "Team work time and check-ins"],
      obj=["Collect and organize your own dataset as a team.",
           "Build a predictive model from the data you collected.",
           "Use LangChain to build an assistant that answers questions using your dataset.",
           "Present your results and code in a GitHub repository."],
      files=[("hooplers_activity.pdf", "Team project: Hooplers data collection, ML and LangChain", "Project brief")],
      videos=[("J7j5tCB_y4w", "LangChain Full Crash Course: AI agents in Python (NeuralNine)")],
      note="There is no class the week of Nov 25 (Thanksgiving break)."),
 dict(n="13", slug="week-13-ethics-and-accessibility", date="Dec 2", title="Ethical Considerations and Accessibility",
      sched="Ethical considerations in data science · HW 10 due Dec 4",
      read=[R_DEON, R_DEONEX, R_A11Y],
      topics=["Data ethics: privacy and data protection (Cambridge Analytica, Equifax)",
              "Statistical and algorithmic bias (COMPAS, facial recognition, hiring algorithms, predictive policing)",
              "Uneven access to data and the digital divide",
              "Using the Deon ethics checklist across data collection, storage, analysis, modeling and deployment",
              "Activity: ethics scenario cards", "Activity: designing an accessible ML application for a user persona"],
      obj=["Identify ethical risks at each stage of a data science project.",
           "Apply the Deon checklist to your own project.",
           "Explain how biased training data leads to biased models.",
           "Design an ML application with accessibility needs in mind, weighing speed, cost and accuracy."],
      files=[("lecture06.pdf", "Lecture 6: Ethics in data science", "Lecture"),
             ("flashcards.pdf", "Activity: ethics scenario cards", "Activity"),
             ("aml_instructions.pdf", "Accessible ML activity: instructions", "Activity"),
             ("aml_problem_card.pdf", "Accessible ML activity: user persona cards", "Activity"),
             ("aml_dataset_stage.pdf", "Accessible ML activity: dataset collection stage", "Activity"),
             ("aml_interface_design.pdf", "Accessible ML activity: interface design stage", "Activity"),
             ("aml_test_deployment.pdf", "Accessible ML activity: testing and deployment stage", "Activity"),
             ("aml_decision_tracker.pdf", "Accessible ML activity: decision tracker worksheet", "Worksheet")],
      nb="Section 7: Ethics, and Section 10: Accessibility in AI and ML",
      videos=[("gV0_raKR2UQ", "Algorithmic Bias and Fairness: Crash Course AI #18"),
              ("og67qeTZPYs", "Algorithmic Bias in AI: what it is and how to fix it (IBM Technology)"),
              ("1Lkfb8MZDBo", "AI and accessibility (Microsoft)")]),
 dict(n="14", slug="week-14-wrap-up-and-exam-preparation", date="Dec 9", title="Wrap-up and Exam Preparation",
      sched="Wrap-up and exam preparation",
      read=[R_100, R_PDH],
      topics=["Course review", "Final exam format: Part A (hands-on ML project submitted as a GitHub repository with a Streamlit or Hugging Face GUI) and Part B (written, open book)"],
      obj=["Run a complete project: EDA, at least four ML models, partial dependence plots and a GUI.",
           "Document a project in a README that someone else can follow.",
           "Review concepts from Python to transformers and ethics for the written exam."],
      files=[("final_partA.pdf", "Final exam Part A: hands-on ML project", "Exam"),
             ("final_exam.pdf", "Final exam Part B: written questions", "Exam")],
      videos=[("PeMlggyqz0Y", "Machine Learning Explained in 100 Seconds (Fireship)")]),
]

def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def wk(m):
    return f"Week {m['n']}"

plan, datasets = [], {}
for m in WEEKS:
    m["out"] = []
    pre = "-".join(m["slug"].split("-")[:2])
    for src, label, kind in m["files"]:
        o = f"{pre}-{slugify(label)}"[:70].rstrip("-") + ".pdf"
        plan.append(dict(src=src, out=o, title=label, kind=kind, module=f"{wk(m)} · {m['date']} · {m['title']}"))
        m["out"].append((o, label, kind))
    for f, label in m.get("data", []):
        datasets.setdefault(f, (label, []))[1].append(m)
plan.append(dict(src="syllabus.pdf", out="syllabus.pdf", title="Course syllabus", kind="Syllabus", module="Fall 2024"))
os.makedirs(OUT, exist_ok=True)
json.dump(plan, open(os.path.join(OUT, "..", "plan.json"), "w"), indent=1)

def w(path, text):
    p = os.path.join(OUT, path); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(text.strip() + "\n")

def fileblock(path, label):
    return f'{{% file src="{path}" %}}\n{label}\n{{% endfile %}}\n'

for m in WEEKS:
    L = [f"# {wk(m)}: {m['title']}\n", f"> **{m['date']}** · {m['sched']}\n"]
    L.append("## Topics and class activities\n"); L += [f"- {t}" for t in m["topics"]]
    L.append("\n## Reading and resources\n"); L += [f"- {r}" for r in m["read"]]
    L.append("\n## Learning objectives\n\nBy the end of this week you should be able to:\n")
    L += [f"{i}. {o}" for i, o in enumerate(m["obj"], 1)]
    if m["out"]:
        L.append("\n## Course materials\n")
        for o, label, kind in m["out"]:
            L.append(fileblock(f"../{A}/{o}", f"{kind}: {label}"))
    if m.get("nb"):
        L.append("## Course notebook\n")
        L.append(f"Work through **{m['nb']}** of the course notebook.\n")
        L.append(f"[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB})\n")
    if m.get("data"):
        L.append("## Datasets\n")
        for f, label in m["data"]:
            L.append(fileblock(f"../{A}/{f}", label))
    if m.get("note"):
        L.append(f'{{% hint style="info" %}}\n{m["note"]}\n{{% endhint %}}\n')
    if m["videos"]:
        L.append("## Videos\n\n*Public videos selected to support this week's topics.*\n")
        for v, t in m["videos"]:
            L.append(f'{{% embed url="{YT}{v}" %}}\n{t}\n{{% endembed %}}\n')
    w(f"{m['slug']}.md", "\n".join(L))

# Notebook page
w("course-notebook.md", f"""
# Course Notebook

The course notebook, *Data Science in Chemical Engineering*, is an interactive Google Colab book with explanations, worked examples, exercises and answer keys. It runs entirely in your browser; you don't need to install anything.

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB})

{fileblock(f"{A}/DataScienceInChemE.ipynb", "Download the notebook (.ipynb)")}
{{% hint style="info" %}}
Opening the notebook from the badge gives you a read-only copy. Choose **File → Save a copy in Drive** to keep your own editable version.
{{% endhint %}}

## Contents and where each section is used

| Section | Topic | Week |
|---|---|---|
| 1 | Foundations of data science | [Week 1 (Aug 26)](week-01a-data-science-and-chemical-engineering.md) |
| 2 | Introduction to Python (exercises 2.1–2.7 and answer key) | [Week 1 (Sep 2)](week-01b-overview-of-python.md) |
| 3 | Exploratory data analysis (exercises 3.1–3.6 and answer key) | [Weeks 2–3](week-02-data-preprocessing.md) |
| 4 | Introduction to machine learning: linear regression, random forest, train/test split, cross-validation | [Weeks 5–6](week-05-introduction-to-machine-learning.md) |
| 5 | GitHub | [Week 9](week-09-github-and-hugging-face.md) |
| 6 | Deploying a graphical user interface (Streamlit and Hugging Face) | [Week 9](week-09-github-and-hugging-face.md) |
| 7 | Ethics and the Deon checklist | [Week 13](week-13-ethics-and-accessibility.md) |
| 8 | Transformers and GPTs | [Weeks 7–8](week-07-08-generative-ai-with-langchain.md) |
| 9 | LangChain | [Weeks 7–8](week-07-08-generative-ai-with-langchain.md) |
| 10 | Accessibility in AI and ML | [Week 13](week-13-ethics-and-accessibility.md) |
| 11 | ML projects in chemical engineering research: microgrid energy-demand app | [Week 11](week-11-team-project-and-applications.md) |

*Notebook organized by Maya Fetzer and Dr. Jude Okolie.*
""")

# Datasets page
DL = ["# Datasets\n", "Datasets used in lectures, labs and projects. Each one is also linked on the week where it is used.\n",
      "| Dataset | Used in |", "|---|---|"]
for f, (label, ms) in datasets.items():
    DL.append(f"| {label} | {', '.join(f'[{wk(x)}]({x[chr(115)+chr(108)+chr(117)+chr(103)]}.md)' for x in ms)} |")
DL.append("")
for f, (label, ms) in datasets.items():
    DL.append(fileblock(f"{A}/{f}", label))
w("datasets.md", "\n".join(DL))

# Assessments page
P = ["# Projects and Assessments\n",
     "| Assessment | Weight |", "|---|---|",
     "| Team project (1) | 15% |", "| Homework (10) | 15% |", "| Class contribution | 5% |",
     "| Individual projects (2) | 20% |", "| GitHub repository | 5% |", "| Tests (3) | 10% |", "| Final exam (open book) | 30% |\n",
     "Homework is due on Mondays. Graded work is scored on a rubric: accuracy and completeness, understanding, innovation and creativity, clarity and presentation, and use of tools and techniques (10 = excellent, 5 = satisfactory, 0 = needs improvement).\n"]
for title, kinds in [("Projects", ["Project brief"]), ("Homework", ["Homework"]), ("Tests and exams", ["Test", "Exam"])]:
    P.append(f"## {title}\n")
    for m in WEEKS:
        for o, label, kind in m["out"]:
            if kind in kinds:
                P.append(fileblock(f"{A}/{o}", f"{label} ({wk(m)})"))
P.append("Test 1 (Rubik's cube algorithm) is described in the Week 1 lecture. Tests and exams are posted as questions only.")
w("projects-and-assessments.md", "\n".join(P))

w("course-information/syllabus.md", f"""
# Syllabus Summary

**CHEG 472: Data Science in Chemical Engineering** · Fall 2024 · Bucknell University

**Instructor:** [Dr. Jude Okolie]({PROFILE}) · **Class:** MWF 1:00–1:50 pm, Dana 213

{fileblock(f"../{A}/syllabus.pdf", "Full course syllabus (PDF)")}
## Course description

Chemical engineering has long relied on sophisticated decision-making to tackle process and product design, optimization, and process safety and efficiency, borrowing tools from applied mathematics and operations research. In recent decades the field has increasingly turned to artificial intelligence, and AI-based methods are now part of a proficient chemical engineer's toolkit.

This course focuses on how data-driven approaches, including AI/ML models, can advance product and process design and new-materials discovery. Unlike conventional data science courses that focus mainly on techniques, it is practical and hands-on, built around structured class practice and end-of-term projects.

## Course learning objectives

By the end of the course you will:

1. Understand the foundational concepts of data science and its applications in chemical engineering.
2. Apply AI and ML methods to optimize process and product design.
3. Use data science tools to improve chemical processes and product designs, including new-materials discovery.
4. Gain hands-on experience through structured class practice and real-world projects.
5. Strengthen problem-solving and decision-making with data-driven insights.
6. Become technically proficient with the programming languages and platforms used in AI/ML.

## Class structure

| Day | Format |
|---|---|
| Monday | Lectures, solutions and discussion |
| Wednesday | Lectures and solutions |
| Friday | Coding labs, discussion and problem solving |

## Software

[Google Colab](https://colab.research.google.com/) (free, browser-based). Familiarize yourself with Colab before the first class. Later weeks also use free [GitHub](https://github.com/), [Streamlit](https://streamlit.io/) and [Hugging Face](https://huggingface.co/) accounts.

## Free textbooks and references

- {R_TP}
- {R_ABS}
- {R_PYCSE}
- {R_PDH}
- {R_100}
- {R_ISL}
- {R_DEON}
""")

rows = []
for m in WEEKS:
    mats = "<br>".join(l for o, l, k in m["out"] if k in ("Lecture", "Workshop", "Project brief", "Homework", "Test", "Exam"))
    rows.append(f"| {m['n']} | {m['date']} | [**{m['title']}**]({m['slug']}.md) | {mats or '—'} | {len(m['videos'])} |")

w("README.md", f"""
---
cover: .gitbook/assets/cover.png
coverY: 0
layout:
  cover:
    visible: true
    size: hero
---

# Welcome

**Fall 2024 · Bucknell University · Department of Chemical Engineering**

**Instructor:** [Dr. Jude Okolie]({PROFILE}), Assistant Professor of Chemical Engineering

Data-driven methods are changing how chemical engineers design processes, discover materials and make decisions. This course takes you from your first lines of Python through data preprocessing, visualization and machine learning to generative AI with LangChain, app deployment on Hugging Face, and the ethics of it all. The work is hands-on throughout, using real chemical engineering datasets.

{{% hint style="info" %}}
This course book collects the Fall 2024 lectures, labs, activities, homework, projects, datasets and the interactive course notebook, organized week by week following the syllabus schedule. Each week also links free readings and public videos that support the topics.
{{% endhint %}}

## Course at a glance

| | |
|---|---|
| **Course** | CHEG 472: Data Science in Chemical Engineering |
| **Format** | 14 weeks · Monday/Wednesday lectures, Friday coding labs, individual and team projects |
| **Tools** | Python, Google Colab, pandas, scikit-learn, Streamlit, Hugging Face, LangChain, GitHub |
| **Notebook** | [Course Notebook]({'course-notebook.md'}) (opens in Colab) |

## Schedule

| Week | Date | Topic | Key materials | Videos |
|---|---|---|---|---|
{chr(10).join(rows)}

## Start here

1. Read the [Syllabus Summary](course-information/syllabus.md) and [Projects and Assessments](projects-and-assessments.md).
2. Open the [Course Notebook](course-notebook.md) in Colab and save a copy to your Drive.
3. Work through the weeks in order: lecture, then the Friday lab, then the notebook section, videos and homework.

## About the instructor

**Jude Okolie** is an Assistant Professor of Chemical Engineering at Bucknell University. Learn more about his teaching and research on his [personal website]({PROFILE}).
""")

S = ["# Table of contents\n", "* [Welcome](README.md)\n", "## Course Information\n",
     "* [Syllabus Summary](course-information/syllabus.md)", "* [Projects and Assessments](projects-and-assessments.md)",
     "* [Course Notebook](course-notebook.md)", "* [Datasets](datasets.md)\n"]
groups = [("Foundations: Python and Data", 0, 5), ("Machine Learning", 5, 7), ("Generative AI and Deployment", 7, 9),
          ("Applications and Projects", 9, 12), ("Ethics and Wrap-up", 12, 14)]
for g, a, b in groups:
    S.append(f"\n## {g}\n")
    for m in WEEKS[a:b]:
        S.append(f"* [{wk(m)} ({m['date']}): {m['title']}]({m['slug']}.md)")
w("SUMMARY.md", "\n".join(S))
w(".gitbook.yaml", "root: ./\n\nstructure:\n  readme: README.md\n  summary: SUMMARY.md")
w("gitbook-docs.yaml", """
$schema: https://api.gitbook.com/gitbook-docs.yaml
site:
  title: "CHEG 472: Data Science in Chemical Engineering"
  structure:
    - type: space
      key: space-cheg472-course-book
      title: CHEG 472 Course Book
      path: course
      default: true
      content:
        directory: ./
""")
print("weeks", len(WEEKS), "pdfs", len(plan), "datasets", len(datasets), "videos", sum(len(m["videos"]) for m in WEEKS))
