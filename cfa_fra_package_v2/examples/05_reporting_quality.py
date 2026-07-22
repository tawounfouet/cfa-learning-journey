from cfafra.datasets import sample_company
from cfafra.quality import assess_reporting_quality

current, prior = sample_company()
assessment = assess_reporting_quality(
    current,
    prior,
    capitalized_costs_current=52,
    capitalized_costs_prior=25,
    nonrecurring_charges_current=24,
    nonrecurring_charges_prior=15,
)
print(assessment.rating, assessment.risk_score)
for flag in assessment.flags:
    print(flag.severity.name, flag.title, "—", flag.observation)
