from pprint import pprint

from cfafra.analysis import FinancialAnalyzer
from cfafra.datasets import sample_company

current, prior = sample_company()
analyzer = FinancialAnalyzer(current, prior)
pprint(analyzer.ratios())
print()
print("Diagnostic:")
for item in analyzer.diagnostic():
    print("-", item)
