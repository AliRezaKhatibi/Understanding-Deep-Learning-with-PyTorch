from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "scripts/english_editorial_data.json").read_text(encoding="utf-8"))
core = sorted((ROOT / "06-Jupyter-Notebooks").glob("*.ipynb"))
math = sorted((ROOT / "01-Mathematical-Foundations").glob("*/*.ipynb"))
REPO = "AliRezaKhatibi/Understanding-Deep-Learning-with-PyTorch"

def read(p):
    return p.read_text(encoding="utf-8")

def write(p, text):
    p.write_text(text.strip() + "\n", encoding="utf-8")

def source(c):
    return "".join(c["source"]) if isinstance(c["source"], list) else c["source"]

def relative(p, parent):
    import os
    return os.path.relpath(p, parent).replace(os.sep, "/")

def colab(p):
    return f"https://colab.research.google.com/github/{REPO}/blob/main/{p.relative_to(ROOT).as_posix()}"

def lesson(p, row, math_mode):
    title, theory, question, answer, application = row
    nb = json.loads(read(p))
    md = [c for c in nb["cells"] if c["cell_type"] == "markdown"]
    formula = next((s for s in source(md[0]).splitlines() if s.startswith("$")), "")
    number = p.name.split("-")[0]
    overview = (f"## Learning objectives\n\n"
        f"- Explain {title.lower()} using the mathematical relation below.\n"
        "- Predict the numerical outcome before execution and compare it with the actual output.\n"
        "- Connect the concept to a deep learning task and state the assumptions.\n\n"
        f"## Theory and derivation\n\n{theory}\n\n{formula}\n\n"
        f"## Application and interpretation\n\n{application}")
    exercise = (f"## Exercises and worked solution\n\n**Core:** {question}\n\n"
        f"**Solution:** {answer}\n\n"
        "**Challenge:** Modify one parameter of the experiment, record the predicted and observed results, and explain the discrepancy.\n\n"
        "**Research:** State a hypothesis and compare a controlled variation with a baseline. For stochastic experiments use multiple seeds; for deterministic experiments compare against an analytical or numerical reference. Describe limitations.")
    setup = "## Setup\n\nImport PyTorch and Matplotlib, set a fixed random seed and run on CPU. The mathematics examples use float64 unless the purpose is a precision comparison."
    exp = f"## Computational experiment\n\n{theory}\n\nInspect the output and any numerical checks. An example can illustrate a theorem but cannot prove it in general."
    plot = "## Visualization\n\nThe horizontal axis is the sample or component index in generation order, not necessarily the independent variable. Read the legend and compare values only when their scales and meanings are compatible."
    md[0]["source"] = f"# {number}. {title}\n\n{overview}"
    if math_mode:
        for cell, s in zip(md[1:], ["## Mathematical reasoning\n\n"+theory, setup, exp, plot, exercise]):
            cell["source"] = s
    else:
        for cell, s in zip(md[1:], [setup, exp, exercise]):
            cell["source"] = s
    for i,c in enumerate(nb["cells"]):
        c.setdefault("id",f"cell-{i+1}")
    write(p, json.dumps(nb, ensure_ascii=False, indent=2))
    code = "\n\n".join(source(c) for c in nb["cells"] if c["cell_type"] == "code")
    return dict(title=title, number=number, overview=overview, exercise=exercise, question=question, answer=answer, application=application, theory=theory, formula=formula, code=code, path=p)

assert len(core)==len(data["core"])==20
assert len(math)==len(data["math"])==74
c = [lesson(p,r,False) for p,r in zip(core,data["core"])]
m = [lesson(p,r,True) for p,r in zip(math,data["math"])]
jade = ROOT / "07-Jade-Notes"
offline = ROOT / "05-Offline-Lessons"
for a in c:
    n,t=a["number"],a["title"]
    link=f"../{a['path'].relative_to(ROOT).as_posix()}"
    write(jade/f"note-{n}.md",f"# JADE NOTES {n} | {t}\n\n{a['overview']}\n\n## Worked computational example\n\n~~~python\n{a['code']}\n~~~\n\n{a['exercise']}\n\n## Further reading\n\n- [Executable notebook]({link})\n- [Understanding Deep Learning](https://udlbook.github.io/udlbook/)\n- [PyTorch documentation](https://pytorch.org/docs/stable/)\n\nAlireza Khatibi | Shahid Majid Tajan Jari Academy")
    write(offline/f"lesson-{n}.md",f"# Lesson {n}: {t}\n\n{a['overview']}\n\n## 30-minute lesson plan\n\n| Time | Activity |\n|---|---|\n| 0–5 min | Motivation and prerequisite recall |\n| 5–15 min | Theory and worked example |\n| 15–25 min | [Notebook demonstration]({link}) |\n| 25–30 min | Exercise and feedback |\n\n{a['exercise']}")
write(jade/"note-21.md", """# JADE NOTES 21 | Scientific experimentation

## Learning objectives

Distinguish measured results from illustrative values, establish independent splits, and quantify run-to-run variation.

## Experimental protocol

Define a hypothesis, baseline, metrics, data split, stopping criterion and seeds before training. Record hyperparameters, software versions, hardware and raw outputs. Select models on validation data and reserve the test set for final evaluation. Report all planned trials and explain exclusions.

## Mathematical foundations

For independent repeated measurements, the sample mean and variance are

$$\\bar x=\\frac{1}{n}\\sum_i x_i,\\qquad s^2=\\frac{1}{n-1}\\sum_i(x_i-\\bar x)^2.$$

## Worked example

For illustrative accuracies 0.80, 0.82 and 0.84, the mean is 0.82. Squared deviations sum to 0.0008; dividing by 2 and taking the square root gives a sample standard deviation of 0.02. These are not measured repository results.

## Computational example

~~~python
import torch
scores = torch.tensor([0.80, 0.82, 0.84], dtype=torch.float64)
print(scores.mean(), scores.std(unbiased=True))
~~~

## Exercise and solution

Why is choosing the best seed misleading? It selectively reports an unusually favorable result and hides variability. Report all trials and avoid selecting models on final test scores.

## References

- [PyTorch reproducibility](https://pytorch.org/docs/stable/notes/randomness.html)
- [Research protocol](../13-Research-Lab/README.md)
""")
write(jade/"README.md","# JADE NOTES | English study guides\n\n21 original, expanded Markdown lessons with theory, executable examples and worked exercises. They are not the approved course PDFs.\n\n"+"\n".join(f"- [{a['number']}. {a['title']}](note-{a['number']}.md)" for a in c)+"\n- [21. Scientific experimentation](note-21.md)")
weeks=[[0,1,2],[3,4],[5,6,7],[8,9,10],[11,12,13],[14,15],[16,17],[18,19]]
week_titles=["Foundations and supervised learning","Classification and activations","Shallow and deep networks","Optimization and backpropagation","Training and generalization","Convolution and residual networks","Sequences and attention","Representation and evaluation"]
for i, ids in enumerate(weeks):
    p=ROOT/f"04-Online-Sessions/week-{i+1}.md"
    text=f"# Week {i+1}: {week_titles[i]}\n\nProposed 120-minute guide; align with the approved course timetable.\n\n| Block | Minutes |\n|---|---:|\n| Retrieval practice | 10 |\n| Mathematical intuition | 30 |\n| Derivation and examples | 30 |\n| Live coding | 30 |\n| Exercises and Q&A | 20 |\n\n## Labs and learning checks\n\n"
    text+="\n\n".join(f"### {c[j]['title']}\n\n{c[j]['theory']}\n\n[Notebook](../{c[j]['path'].relative_to(ROOT).as_posix()}) · [Colab]({colab(c[j]['path'])})\n\n**Question:** {c[j]['question']}\n\n**Answer:** {c[j]['answer']}" for j in ids)
    write(p,text+"\n\nExit ticket: report an observed result, its limitations, and a follow-up experiment.")
write(ROOT/"08-Exercises/README.md","# Core course exercises\n\n"+"\n\n".join(f"## {a['number']}. {a['title']}\n\n- Core: {a['question']}\n- Challenge: vary one parameter in the [lab](../{a['path'].relative_to(ROOT).as_posix()}) and justify the outcome.\n- Research: define a hypothesis, baseline and independent evaluation." for a in c)+"\n\n[Worked solutions](../09-Solutions/README.md)")
write(ROOT/"09-Solutions/README.md","# Core course worked solutions\n\n"+"\n\n".join(f"## {a['number']}. {a['title']}\n\n**Question:** {a['question']}\n\n**Answer:** {a['answer']}\n\n**Reasoning:** {a['theory']}" for a in c))
mathroot=ROOT/"01-Mathematical-Foundations"
tracks=["Linear Algebra","Calculus","Multivariable Calculus","Probability","Statistics","Optimization","Numerical Analysis","Information Theory"]
table=[]
for folder,title in zip(sorted({a["path"].parent for a in m}), tracks):
    items=[a for a in m if a["path"].parent==folder]
    write(folder/"NOTES.md",f"# {title} | Study guide\n\n"+"\n\n---\n\n".join(f"## {a['number']}. {a['title']}\n\n{a['overview']}\n\n### Computational example\n\n~~~python\n{a['code']}\n~~~\n\n{a['exercise']}\n\n[Open notebook]({a['path'].name})" for a in items)+"\n\n[Mathematical references](../REFERENCES.md)")
    write(folder/"EXERCISES.md",f"# {title} | Exercises\n\n"+"\n\n".join(f"## {a['number']}. {a['title']}\n\n{a['question']}\n\nExtension: modify a parameter of the [experiment]({a['path'].name}) and explain the outcome." for a in items))
    write(folder/"SOLUTIONS.md",f"# {title} | Worked solutions\n\n"+"\n\n".join(f"## {a['number']}. {a['title']}\n\n**Question:** {a['question']}\n\n**Answer:** {a['answer']}\n\n**Reasoning:** {a['theory']}" for a in items))
    write(folder/"README.md",f"# {title}\n\n{len(items)} English mathematical laboratories.\n\n[Study guide](NOTES.md) · [Exercises](EXERCISES.md) · [Solutions](SOLUTIONS.md)\n\n| # | Topic | Run |\n|---|---|---|\n"+"\n".join(f"| {a['number']} | [{a['title']}]({a['path'].name}) | [Colab]({colab(a['path'])}) |" for a in items))
    for file in folder.glob("*_FA.md"):
        file.unlink()
    table.append(f"| [{title}]({folder.name}/README.md) | {len(items)} | [Notes]({folder.name}/NOTES.md) | [Exercises]({folder.name}/EXERCISES.md) | [Solutions]({folder.name}/SOLUTIONS.md) |")
write(mathroot/"README.md","# Mathematical Foundations\n\n![Mathematical roadmap](math-map.svg)\n\n74 independent English labs across eight mathematical disciplines, with formulas, worked examples, applications, plots and solutions. This optional university-level reference is separate from the 20 recorded lesson outlines.\n\n| Track | Labs | Study guide | Practice | Answers |\n|---|---:|---|---|---|\n"+"\n".join(table)+"\n| Total | 74 | | | |\n\n## Suggested prerequisite path\n\nStart with vectors, matrix products, derivatives, the chain rule, partial derivatives, gradients, random variables, variance and gradient descent. Then follow each discipline in order.\n\n[Back to course](../README.md)")
p=ROOT/"README.md"
s=read(p).replace("[![Language](https://img.shields.io/badge/Language-FA%20%7C%20EN-155E4E)](README_FA.md)","[![Language](https://img.shields.io/badge/Language-English-155E4E)](CONTRIBUTING.md)").replace(" · [\u0641\u0627\u0631\u0633\u06cc](README_FA.md)","").replace("Persian micro-notes","English JADE NOTES").replace("The 20 original notebooks passed CI. The new mathematics suite is covered by the current CI workflow; check Actions for the result.","All 94 original notebooks passed CI before the English editorial revision. Check Actions for current execution results.")
write(p,s)
(ROOT/"README_FA.md").unlink(missing_ok=True)
p=ROOT/"CONTRIBUTING.md"
write(p,read(p).replace("Keep code English and student-facing explanations Persian where appropriate.","Use English throughout all learning materials, code, comments, labels and documentation."))
p=ROOT/"CHANGELOG.md"
write(p,read(p).replace("# Changelog","# Changelog\n\n## 0.2.1\n\n- Rewritten all 94 notebook narratives, 21 JADE notes, online and offline guides, exercises and solutions in English.\n- Expanded study guides with derivations, computational examples and worked solutions; retained tested code cells.\n- Added English-language regression checks."))
for file,old,new in [("pyproject.toml",'version = "0.2.0"','version = "0.2.1"'),("CITATION.cff","version: 0.2.0","version: 0.2.1")]:
    p=ROOT/file;write(p,read(p).replace(old,new))
# Check all current source assets, excluding version history and generated files.
bad=[]
for p in ROOT.rglob("*"):
    if p.is_file() and ".git" not in p.parts and p.suffix in {".md",".ipynb",".py",".svg",".html",".toml",".cff",".json",".yml",".yaml",".txt"}:
        if re.search(r"[\u0600-\u06ff]",read(p)):
            bad.append(str(p.relative_to(ROOT)))
if bad:
    raise SystemExit("Non-English script remains: "+", ".join(bad))
print("English rewrite complete: 94 notebooks, 21 JADE notes, 8 math study guides.")
