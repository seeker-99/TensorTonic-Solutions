## **When AUC Is Useful**

**Imbalanced datasets:** AUC is not affected by class proportions. A model with AUC = 0.9 on 1% positives is as impressive as AUC = 0.9 on 50% positives.

---



- **X-axis:** False Positive Rate (FPR) = FP / (FP + TN)
- **Y-axis:** True Positive Rate (TPR) = TP / (TP + FN)

---


## **When AUC Can Be Misleading**

**When cost of errors differs:** AUC treats FP and FN symmetrically. If false negatives are much worse than false positives (e.g., disease screening), AUC may not capture this.

---

---

---

--

sum of trapezoids